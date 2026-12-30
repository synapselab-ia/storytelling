from __future__ import annotations

import argparse
import os
from pathlib import Path


from tools.bookctl import ROOT, markdown_context, project_path

DEFAULT_AUDIT_MODELS = ("gemini-3.7-flash", "gemini-3.6-flash")


def build_context(project: Path) -> str:
    return markdown_context(ROOT, project, all_sources=True, command="verify", procedure="audit")


def audit_models() -> tuple[str, ...]:
    configured = os.environ.get("GEMINI_AUDITOR_MODEL")
    if configured:
        return (configured, *DEFAULT_AUDIT_MODELS)
    return DEFAULT_AUDIT_MODELS


def generate_report(client, prompt: str) -> tuple[str, str]:
    from google.genai import errors

    last_server_error: errors.ServerError | None = None
    attempted: set[str] = set()

    for model in audit_models():
        if model in attempted:
            continue
        attempted.add(model)

        try:
            response = client.models.generate_content(model=model, contents=prompt)
            text = response.text or ""
            if not text.strip():
                raise RuntimeError(f"Modelo {model} retornou resposta vazia")
            return model, text
        except errors.ServerError as exc:
            last_server_error = exc
            print(f"WARNING: {model} indisponível no momento; tentando fallback.")

    if last_server_error is not None:
        raise last_server_error
    raise RuntimeError("Nenhum modelo de auditoria disponível")


def main() -> None:
    parser = argparse.ArgumentParser(description="Auditoria externa opcional (envia contexto ao Gemini).")
    parser.add_argument("--project", help="slug do livro; obrigatório se houver múltiplos")
    args = parser.parse_args()
    project = project_path(ROOT, args.project)
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY não configurada")

    context = build_context(project)
    if not context.strip():
        raise RuntimeError("Nenhum contexto narrativo encontrado para auditoria")

    prompt = f"""Você é um auditor de continuidade de um repositório de ficção.

Analise o contexto versionado abaixo como um conjunto hierárquico de fontes de verdade.
Respeite explicitamente START_HERE.md, CONSTITUTION.md e PRECEDENCE.md.

Objetivos:
1. identificar contradições objetivas entre canon, story, STATUS e regras editoriais;
2. identificar fatos tratados como fechados em um arquivo mas ainda abertos em outro;
3. apontar violações de timeline, conhecimento, revelação, estado físico ou regras sobrenaturais;
4. distinguir decisões realmente inconsistentes de decisões simplesmente ainda abertas;
5. não inventar fatos para preencher lacunas.

Formato do relatório:
- ERROR: inconsistência objetiva e bloqueante;
- WARNING: possível problema semântico/editorial que exige julgamento;
- INFO: observação não bloqueante.

Se não houver ERROR objetivo, diga explicitamente: "NO BLOCKING ERRORS".
Não reescreva a história e não proponha canon novo como se fosse correção automática.

CONTEXTO VERSIONADO:
{context}
"""

    from google import genai

    client = genai.Client(api_key=api_key)
    model, report = generate_report(client, prompt)

    print(f"--- RELATÓRIO DE AUDITORIA NARRATIVA ({project.name}, {model}) ---")
    print(report)


if __name__ == "__main__":
    main()
