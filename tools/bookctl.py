"""Portable, offline helpers for the Storytelling repository."""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAYERS = ("canon", "story", "editorial", "manuscript", "generated", "tests")
AUTHORITY_LAYERS = ("canon", "story", "editorial", "manuscript")
GLOBAL_FILES = (
    "START_HERE.md", ".ai/CONSTITUTION.md", ".ai/PRECEDENCE.md",
    ".ai/WORKFLOW.md", ".ai/commands/README.md", "editorial/GLOBAL_WRITING_RULES.md",
)
COMMANDS = ("explore", "propose", "apply", "verify", "archive")
PROCEDURES = ("new", "explore", "worldbuild", "character", "plot", "outline",
              "write", "review", "audit", "canon", "resume")
ACTIVE_STATES = ("proposed", "applied", "verified")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def fail(message: str) -> None:
    raise ValueError(message)


def check_slug(slug: str) -> None:
    if not SLUG.fullmatch(slug):
        fail("Slug inválido: use letras minúsculas ASCII, números e hífens.")


def inside(path: Path, base: Path) -> Path:
    resolved = path.resolve()
    if not resolved.is_relative_to(base.resolve()):
        fail(f"Caminho fora do escopo: {path}")
    return resolved


def projects(root: Path) -> list[str]:
    return sorted(p.name for p in (root / "projects").iterdir()
                  if p.is_dir() and not p.is_symlink() and not p.name.startswith("_")
                  and SLUG.fullmatch(p.name))


def project_path(root: Path, slug: str | None) -> Path:
    if slug is None:
        options = projects(root)
        if len(options) != 1:
            fail("Informe o slug explicitamente. Projetos: " + (", ".join(options) or "nenhum"))
        slug = options[0]
    check_slug(slug)
    target = root / "projects" / slug
    if target.is_symlink() or not target.is_dir():
        fail(f"Projeto inexistente ou inválido: {slug}")
    return inside(target, root / "projects")


def new_project(root: Path, slug: str, title: str) -> Path:
    check_slug(slug)
    title = title.strip()
    if not title or "\n" in title or "\r" in title:
        fail("Informe um título não vazio, em uma única linha.")
    directory = root / "projects"
    target = directory / slug
    if target.exists() or target.is_symlink():
        fail(f"Projeto já existe: {slug}. Nenhum arquivo foi modificado.")
    index = directory / "README.md"
    index_before = index.read_text(encoding="utf-8")
    marker = "## Projetos ativos\n"
    if marker not in index_before:
        fail("Índice de projetos sem seção Projetos ativos; corrija antes de criar.")
    template = directory / "_template"
    if any(path.is_symlink() for path in template.rglob("*")):
        fail("Template contém link simbólico.")
    # mkdir is exclusive, so a concurrently created destination is never removed.
    target.mkdir()
    try:
        shutil.copytree(template, target, dirs_exist_ok=True)
        p = target / "PROJECT.md"
        s = p.read_text(encoding="utf-8")
        p.write_text(s.replace("- Working title:", f"- Working title: {title}", 1)
                     .replace("- Slug:", f"- Slug: {slug}", 1)
                     .replace("- Status:", "- Status: concepção", 1), encoding="utf-8")
        line = f"\n- `{slug}/`: **{title}** (concepção).\n"
        index.write_text(index_before.replace(marker, marker + line, 1), encoding="utf-8")
    except Exception:
        shutil.rmtree(target)
        if index.read_text(encoding="utf-8") != index_before:
            index.write_text(index_before, encoding="utf-8")
        raise
    return target


def active_change(project: Path) -> Path | None:
    changes = project / "changes"
    active = changes / "active"
    for directory in (changes, active):
        if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
            fail(f"Diretório de alterações inválido: {directory}")
    if not active.exists():
        return None
    options = list(active.iterdir())
    if any(not p.is_dir() or p.is_symlink() or not SLUG.fullmatch(p.name) for p in options):
        fail("Registro ativo inválido; use diretórios com IDs válidos.")
    if len(options) > 1:
        fail("Há múltiplas alterações ativas; resolva antes de continuar.")
    return options[0] if options else None


def change_state(change: Path) -> str:
    record = change / "CHANGE.md"
    if record.is_symlink() or not record.is_file():
        fail(f"CHANGE.md ausente/inválido: {change}")
    matches = re.findall(r"^Status: ([a-z]+)[ \t]*$", record.read_text(encoding="utf-8"), re.M)
    if len(matches) != 1 or matches[0] not in (*ACTIVE_STATES, "archived"):
        fail(f"Status inválido em {record}")
    return matches[0]


def new_change(root: Path, project: Path, identifier: str) -> Path:
    check_slug(identifier)
    if active_change(project) is not None:
        fail("Já existe uma alteração ativa; conclua ou resolva a anterior.")
    changes = project / "changes"
    archive = changes / "archive"
    old = archive / identifier
    if archive.is_symlink() or (archive.exists() and not archive.is_dir()):
        fail("Diretório de arquivo inválido.")
    if old.exists() or old.is_symlink():
        fail(f"ID já arquivado: {identifier}")
    template = (root / ".ai/templates/CHANGE.md").read_text(encoding="utf-8")
    destination = changes / "active" / identifier
    destination.mkdir(parents=True)
    try:
        record = template.replace("# Mudança: [título]", f"# Mudança: {identifier}", 1)
        record = record.replace("ID:\n", f"ID: {identifier}\n", 1)
        record = record.replace("Projeto:\n", f"Projeto: {project.name}\n", 1)
        (destination / "CHANGE.md").write_text(record, encoding="utf-8")
        (destination / "drafts").mkdir()
    except Exception:
        shutil.rmtree(destination)
        raise
    return destination


def validation_errors_for_changes(project: Path) -> list[str]:
    errors = []
    try:
        active = active_change(project)
        if active and change_state(active) not in ACTIVE_STATES:
            errors.append(f"{project.name}: alteração ativa com estado de arquivo.")
    except (OSError, ValueError) as exc:
        errors.append(f"{project.name}: {exc}")
        active = None
    archive = project / "changes" / "archive"
    if archive.is_symlink() or (archive.exists() and not archive.is_dir()):
        errors.append(f"{project.name}: diretório de arquivo inválido.")
        return errors
    archived = list(archive.iterdir()) if archive.is_dir() else []
    for change in archived:
        if not change.is_dir() or change.is_symlink() or not SLUG.fullmatch(change.name):
            errors.append(f"{project.name}: registro arquivado inválido: {change.name}")
            continue
        try:
            if change_state(change) != "archived":
                errors.append(f"{project.name}: arquivo com estado não concluído: {change.name}")
        except (OSError, ValueError) as exc:
            errors.append(f"{project.name}: {exc}")
    if active and any(p.name == active.name for p in archived):
        errors.append(f"{project.name}: ID ativo já consta no arquivo: {active.name}")
    for change in ([active] if active else []) + archived:
        if not change.is_dir() or change.is_symlink():
            continue
        drafts = change / "drafts"
        if drafts.is_symlink() or (drafts.exists() and not drafts.is_dir()):
            errors.append(f"{project.name}: drafts inválido: {change.name}")
            continue
        for p in drafts.rglob("*"):
            if p.is_file():
                relative = p.relative_to(drafts)
                allowed = (relative == Path("PROJECT.md") or
                           (len(relative.parts) > 1 and relative.parts[0] in (*AUTHORITY_LAYERS, "tests")))
                if not allowed:
                    errors.append(f"{project.name}: destino candidato fora do escopo: {relative}")
    return errors


def markdown_context(root: Path, project: Path, includes: list[str] | None = None,
                     *, all_sources: bool = False, command: str | None = None,
                     procedure: str | None = None, include_change: bool = False) -> str:
    files = [root / f for f in GLOBAL_FILES]
    if command:
        if command not in COMMANDS:
            fail(f"Comando desconhecido: {command}")
        files.append(root / ".ai" / "commands" / f"{command}.md")
    if procedure:
        if procedure not in PROCEDURES:
            fail(f"Procedimento desconhecido: {procedure}")
        files.append(root / ".ai" / "procedures" / f"{procedure}.md")
    global_paths = set(files)
    files.extend(project / f for f in ("PROJECT.md", "STATUS.md"))
    files.extend(project / f for f in ("AGENTS.md", "GEMINI.md") if (project / f).is_file())
    if all_sources:
        for layer in AUTHORITY_LAYERS:
            files.extend(sorted((project / layer).rglob("*.md")))
    for name in includes or []:
        candidate = project / name
        if candidate.suffix != ".md" or not candidate.is_file():
            fail(f"Arquivo Markdown inexistente: {name}")
        relative = inside(candidate, project).relative_to(project)
        if relative.parts[0] in ("generated", "tests", "changes"):
            fail(f"Material derivado/teste não é contexto autorizado automaticamente: {name}")
        files.append(candidate)
    sections = []
    seen = set()
    for path in files:
        base = root if path in global_paths else project
        path = inside(path, base)
        if path in seen:
            continue
        if not path.is_file():
            fail(f"Contexto obrigatório ausente: {path.relative_to(root)}")
        seen.add(path)
        sections.append(f"===== {path.relative_to(root)} =====\n{path.read_text(encoding='utf-8')}")
    if include_change:
        active = active_change(project)
        if active is None:
            fail("Nenhuma alteração ativa neste projeto.")
        if change_state(active) not in ACTIVE_STATES:
            fail("Alteração ativa com estado inválido.")
        sections.append("===== ALTERAÇÃO ATIVA: MATERIAL CANDIDATO, NÃO CANÔNICO =====")
        for path in [active / "CHANGE.md", *sorted((active / "drafts").rglob("*.md"))]:
            path = inside(path, active)
            sections.append(f"===== {path.relative_to(root)} =====\n{path.read_text(encoding='utf-8')}")
    return "\n\n".join(sections)


def validate(root: Path, slug: str | None = None) -> list[str]:
    errors = []
    required = list(GLOBAL_FILES) + ["README.md", "AGENTS.md", "GEMINI.md",
                "projects/README.md", ".ai/templates/CHAPTER_BRIEF.md",
                ".ai/templates/DECISION_RECORD.md"]
    required += [f".ai/commands/{name}.md" for name in COMMANDS]
    required += [f".ai/procedures/{name}.md" for name in PROCEDURES]
    required.append(".ai/templates/CHANGE.md")
    for name in required:
        path = root / name
        if not path.is_file() or path.is_symlink() or not path.read_text(encoding="utf-8").strip():
            errors.append(f"arquivo global ausente/vazio/inválido: {name}")
    targets = [root / "projects" / "_template"]
    targets += [project_path(root, slug)] if slug else [
        project_path(root, name) for name in projects(root)]
    if slug is None:
        for path in (root / "projects").iterdir():
            if path.name == "_template" or not (path.is_dir() or path.is_symlink()):
                continue
            if path.name not in projects(root):
                errors.append(f"diretório de projeto inválido: {path.name}")
    for project in targets:
        if project.is_symlink() or not project.is_dir():
            errors.append(f"projeto/template inválido: {project.name}")
            continue
        for name in ("PROJECT.md", "STATUS.md"):
            p = project / name
            if not p.is_file() or p.is_symlink() or not p.read_text(encoding="utf-8").strip():
                errors.append(f"{project.name}: arquivo obrigatório inválido: {name}")
        for layer in LAYERS:
            p = project / layer
            if not p.is_dir() or p.is_symlink():
                errors.append(f"{project.name}: camada ausente/inválida: {layer}/")
        errors.extend(validation_errors_for_changes(project))
        for p in project.rglob("*"):
            if p.is_symlink():
                errors.append(f"{project.name}: link simbólico não permitido: {p.relative_to(project)}")
    return errors


def main(argv: list[str] | None = None, *, root: Path = ROOT) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("list", help="listar livros")
    new = sub.add_parser("new", help="copiar template sem sobrescrever")
    new.add_argument("slug")
    new.add_argument("--title", required=True)
    status = sub.add_parser("status", help="ler STATUS.md")
    status.add_argument("slug", nargs="?")
    context = sub.add_parser("context", help="imprimir contexto local, sem API")
    context.add_argument("slug", nargs="?")
    context.add_argument("--include", action="append", default=[], metavar="ARQUIVO_RELATIVO")
    context.add_argument("--all-sources", action="store_true", help="incluir fontes Markdown recursivas")
    context.add_argument("--command", choices=COMMANDS)
    context.add_argument("--procedure", choices=PROCEDURES, help="procedimento interno opcional")
    context.add_argument("--change", action="store_true", help="incluir alteração ativa rotulada")
    change = sub.add_parser("change", help="consultar/inicializar o registro de alteração")
    change.add_argument("slug", nargs="?")
    change.add_argument("--new", metavar="ID", help="criar esqueleto de proposta, sem promover fontes")
    check = sub.add_parser("validate", help="validar estrutura, não enredo")
    check.add_argument("slug", nargs="?")
    args = parser.parse_args(argv)
    try:
        if args.action == "list":
            print("\n".join(projects(root)) or "Nenhum projeto.")
        elif args.action == "new":
            print(f"Criado: {new_project(root, args.slug, args.title).relative_to(root)}")
        elif args.action == "status":
            project = project_path(root, args.slug)
            print(inside(project / "STATUS.md", project).read_text(encoding="utf-8"))
        elif args.action == "context":
            print(markdown_context(root, project_path(root, args.slug), args.include,
                                   all_sources=args.all_sources, command=args.command,
                                   procedure=args.procedure, include_change=args.change))
        elif args.action == "change":
            project = project_path(root, args.slug)
            if args.new:
                path = new_change(root, project, args.new)
                print(f"Criada: {path.relative_to(root)}. Complete CHANGE.md antes de aplicar.")
            else:
                path = active_change(project)
                if path is None:
                    print("Nenhuma alteração ativa.")
                else:
                    state = change_state(path)
                    print(f"{path.relative_to(root)}: {state}")
        elif args.action == "validate":
            errors = validate(root, args.slug)
            if errors:
                for error in errors:
                    print(f"ERROR: {error}", file=sys.stderr)
                return 1
            print("OK: estrutura verificada. Nenhuma conclusão sobre consistência narrativa.")
        return 0
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
