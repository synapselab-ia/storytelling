import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

from tools import bookctl


class BookctlTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for name in (".ai", "editorial"):
            shutil.copytree(bookctl.ROOT / name, self.root / name)
        for name in ("README.md", "START_HERE.md", "AGENTS.md", "GEMINI.md"):
            shutil.copy2(bookctl.ROOT / name, self.root / name)
        (self.root / "projects").mkdir()
        shutil.copytree(bookctl.ROOT / "projects" / "_template",
                        self.root / "projects" / "_template")
        shutil.copy2(bookctl.ROOT / "projects" / "README.md", self.root / "projects" / "README.md")
        self.a = bookctl.new_project(self.root, "livro-a", "Livro A")

    def test_new_book_populates_identity_and_index(self):
        self.assertIn("Working title: Livro A", (self.a / "PROJECT.md").read_text())
        self.assertIn("Slug: livro-a", (self.a / "PROJECT.md").read_text())
        self.assertIn("livro-a/", (self.root / "projects/README.md").read_text())
        self.assertEqual(bookctl.validate(self.root), [])

    def test_existing_project_not_overwritten(self):
        snapshot = (self.a / "PROJECT.md").read_bytes()
        with self.assertRaises(ValueError):
            bookctl.new_project(self.root, "livro-a", "Título diferente")
        self.assertEqual((self.a / "PROJECT.md").read_bytes(), snapshot)

    def test_traversal_slug_rejected(self):
        with self.assertRaises(ValueError):
            bookctl.new_project(self.root, "../fora", "Inválido")

    def test_template_not_listed_and_single_selection(self):
        self.assertEqual(bookctl.projects(self.root), ["livro-a"])
        self.assertEqual(bookctl.project_path(self.root, None), self.a)

    def test_multiple_projects_require_selection(self):
        bookctl.new_project(self.root, "livro-b", "Livro B")
        with self.assertRaises(ValueError):
            bookctl.project_path(self.root, None)
        self.assertEqual(bookctl.project_path(self.root, "livro-a"), self.a)

    def test_targeted_context(self):
        (self.a / "story" / "brief.md").write_text("BRIEF ALFA")
        (self.a / "canon" / "other.md").write_text("NAO CARREGAR")
        context = bookctl.markdown_context(self.root, self.a, ["story/brief.md"], command="apply", procedure="write")
        self.assertIn("BRIEF ALFA", context)
        self.assertIn(".ai/commands/apply.md", context)
        self.assertIn(".ai/procedures/write.md", context)
        self.assertIn("PROJECT.md", context)
        self.assertNotIn("NAO CARREGAR", context)

    def test_recursive_context_and_project_isolation(self):
        b = bookctl.new_project(self.root, "livro-b", "Livro B")
        folder = self.a / "canon" / "characters"
        folder.mkdir()
        (folder / "nested.md").write_text("PERSONAGEM ALFA")
        (b / "canon" / "secret.md").write_text("SEGREDO BETA")
        (self.a / "generated" / "draft.md").write_text("DERIVADO ALFA")
        (self.a / "tests" / "fixture.md").write_text("FIXTURE ALFA")
        result = bookctl.markdown_context(self.root, self.a, all_sources=True)
        self.assertIn("PERSONAGEM ALFA", result)
        for rejected in ["SEGREDO BETA", "DERIVADO ALFA", "FIXTURE ALFA"]:
            self.assertNotIn(rejected, result)

    def test_cross_project_include_rejected(self):
        b = bookctl.new_project(self.root, "livro-b", "Livro B")
        with self.assertRaises(ValueError):
            bookctl.markdown_context(self.root, self.a, ["../livro-b/PROJECT.md"])
        with self.assertRaises(ValueError):
            bookctl.markdown_context(self.root, self.a, [str(b / "PROJECT.md")])

    def test_symlink_escape_rejected(self):
        b = bookctl.new_project(self.root, "livro-b", "Livro B")
        (self.a / "canon" / "escape.md").symlink_to(b / "PROJECT.md")
        with self.assertRaises(ValueError):
            bookctl.markdown_context(self.root, self.a, all_sources=True)
        self.assertTrue(any("simbólico" in e for e in bookctl.validate(self.root)))

    def test_missing_files_and_layers(self):
        (self.a / "STATUS.md").unlink()
        shutil.rmtree(self.a / "canon")
        errors = bookctl.validate(self.root)
        self.assertTrue(any("STATUS.md" in e for e in errors))
        self.assertTrue(any("canon/" in e for e in errors))
        with self.assertRaises(ValueError):
            bookctl.markdown_context(self.root, self.a)

    def test_generated_explicit_include_rejected(self):
        (self.a / "generated/foo.md").write_text("DERIVADO")
        with self.assertRaises(ValueError):
            bookctl.markdown_context(self.root, self.a, ["generated/foo.md"])

    def test_validation_cli_exit_codes(self):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream):
            self.assertEqual(bookctl.main(["validate"], root=self.root), 0)
            (self.a / "PROJECT.md").unlink()
            self.assertEqual(bookctl.main(["validate"], root=self.root), 1)
        self.assertIn("ERROR", stream.getvalue())

    def test_context_deduplicates_sources(self):
        result = bookctl.markdown_context(self.root, self.a, ["PROJECT.md", "PROJECT.md"],
                                           all_sources=True, command="verify", procedure="audit")
        self.assertEqual(result.count("===== projects/livro-a/PROJECT.md ====="), 1)

    def test_public_commands_exactly_five(self):
        self.assertEqual(bookctl.COMMANDS, ("explore", "propose", "apply", "verify", "archive"))
        with self.assertRaises(ValueError):
            bookctl.markdown_context(self.root, self.a, command="write")
        self.assertIn("Procedimento: write", bookctl.markdown_context(
            self.root, self.a, command="apply", procedure="write"))

    def test_new_change_scaffold_and_one_active(self):
        change = bookctl.new_change(self.root, self.a, "sistema-magia")
        self.assertEqual(bookctl.active_change(self.a), change)
        self.assertEqual(bookctl.change_state(change), "proposed")
        self.assertEqual(bookctl.validate(self.root), [])
        self.assertIn("Projeto: livro-a", (change / "CHANGE.md").read_text())
        with self.assertRaises(ValueError):
            bookctl.new_change(self.root, self.a, "outro-sistema")

    def test_changes_are_not_authoritative_context(self):
        change = bookctl.new_change(self.root, self.a, "sistema-magia")
        candidate = change / "drafts" / "canon" / "magic.md"
        candidate.parent.mkdir()
        candidate.write_text("CANDIDATO MAGIA")
        official = self.a / "canon" / "magic.md"
        official.write_text("MAGIA OFICIAL")
        base_context = bookctl.markdown_context(self.root, self.a, all_sources=True)
        self.assertIn("MAGIA OFICIAL", base_context)
        self.assertNotIn("CANDIDATO MAGIA", base_context)
        staged = bookctl.markdown_context(self.root, self.a, all_sources=True, include_change=True)
        self.assertIn("MATERIAL CANDIDATO, NÃO CANÔNICO", staged)
        self.assertIn("CANDIDATO MAGIA", staged)
        with self.assertRaises(ValueError):
            bookctl.markdown_context(self.root, self.a, [str(candidate.relative_to(self.a))])

    def test_archived_change_id_is_not_reused(self):
        change = bookctl.new_change(self.root, self.a, "sistema-magia")
        archive = self.a / "changes" / "archive"
        archive.mkdir()
        record = change / "CHANGE.md"
        record.write_text(record.read_text().replace("Status: proposed", "Status: archived"))
        change.rename(archive / change.name)
        self.assertIsNone(bookctl.active_change(self.a))
        self.assertEqual(bookctl.validate(self.root), [])
        self.assertNotIn("sistema-magia/CHANGE.md", bookctl.markdown_context(
            self.root, self.a, all_sources=True))
        with self.assertRaises(ValueError):
            bookctl.new_change(self.root, self.a, "sistema-magia")

    def test_change_invalid_state_detected(self):
        change = bookctl.new_change(self.root, self.a, "sistema-magia")
        record = change / "CHANGE.md"
        record.write_text(record.read_text().replace("Status: proposed", "Status: archived"))
        self.assertTrue(any("ativa com estado" in e for e in bookctl.validate(self.root)))

    def test_change_invalid_candidate_destination(self):
        change = bookctl.new_change(self.root, self.a, "sistema-magia")
        (change / "drafts" / "STATUS.md").write_text("Não permitido")
        self.assertTrue(any("destino candidato" in e for e in bookctl.validate(self.root)))

    def test_two_active_changes_detected(self):
        change = bookctl.new_change(self.root, self.a, "primeira")
        shutil.copytree(change, change.parent / "segunda")
        self.assertTrue(any("múltiplas alterações ativas" in e for e in bookctl.validate(self.root)))

    def test_changes_separate_by_book(self):
        b = bookctl.new_project(self.root, "livro-b", "Livro B")
        a_change = bookctl.new_change(self.root, self.a, "sistema-magia")
        b_change = bookctl.new_change(self.root, b, "sistema-magia")
        (b_change / "CHANGE.md").write_text("Status: proposed\nSEGREDO BETA")
        self.assertEqual(bookctl.active_change(self.a), a_change)
        self.assertNotIn("SEGREDO BETA", bookctl.markdown_context(self.root, self.a, include_change=True))
        self.assertEqual(bookctl.validate(self.root), [])


if __name__ == "__main__":
    unittest.main()
