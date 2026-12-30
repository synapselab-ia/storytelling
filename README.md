# Storytelling

Repositório monorepo para planejamento, escrita, revisão e validação de romances assistidos por IA.

O objetivo é manter o **Git como fonte de verdade** e permitir que diferentes agentes (GPT, Gemini ou outros) trabalhem nos mesmos projetos sem depender da memória de um chat específico.

## Princípios

- Cada livro vive isolado em `projects/<slug>/`.
- Regras compartilhadas vivem na raiz e não devem ser duplicadas dentro dos projetos.
- Canon, planejamento e manuscrito são camadas diferentes.
- A IA nunca deve inventar canon para preencher lacunas.
- Mudanças relevantes de canon devem ser explícitas e versionadas.
- Conteúdo em `generated/` é derivado e nunca tem autoridade sobre a fonte de verdade.

## Entrada para agentes

Antes de trabalhar neste repositório, leia `START_HERE.md`.

Adaptadores específicos:

- GPT / Codex: `AGENTS.md`
- Gemini: `GEMINI.md`

As regras canônicas dos agentes ficam em `.ai/`, para evitar duplicação entre fornecedores.

## Ciclo de produção

O [fluxo de cinco comandos](.ai/commands/README.md) adapta a metodologia do OpenSpec à produção literária: `$explore`, `$propose`, `$apply`, `$verify`, `$archive`. A IA seleciona internamente os procedimentos de universo, personagens, trama, escrita, revisão e auditoria.

Para usar em um chat, peça à IA que leia START_HERE.md, selecione o livro (ou informe que deseja criar outro) e invoque o comando correspondente. Não há necessidade de instalar OpenSpec ou memorizar comandos adicionais.

As alterações ficam em changes/active/ durante proposta, execução e verificação, e são consolidadas nas fontes oficiais ao arquivar. As [ferramentas locais](tools/README.md) são opcionais e não chamam APIs.

## Estrutura

```text
storytelling/
├── START_HERE.md
├── AGENTS.md
├── GEMINI.md
├── .ai/                   # regras, etapas, procedimentos e modelos
├── editorial/
├── schemas/
├── tools/
└── projects/
    ├── _template/
    ├── livro-a/
    └── livro-b/
```

## Continuar em outro chat

Exemplo de instrução:

> Acesse meu repositório `storytelling`, leia `START_HERE.md` e continue o projeto indicado seguindo a fonte de verdade do repositório.

Nunca presuma contexto ausente de conversas anteriores: recupere-o do repositório.