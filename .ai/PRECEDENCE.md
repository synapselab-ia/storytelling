# Precedence and Conflict Resolution

Quando duas fontes entrarem em conflito, aplique esta ordem de autoridade dentro do mesmo projeto:

1. Dados canônicos estruturados explicitamente marcados como fonte de verdade.
2. Arquivos canônicos narrativos do projeto (`canon/`).
3. Regras estruturais e decisões aprovadas de `story/`.
4. Briefs e outlines de capítulos/cenas.
5. Manuscrito aprovado existente.
6. Notas de trabalho e rascunhos.
7. Conteúdo derivado em `generated/`.
8. Inferência, memória ou suposição do agente.

## Regras de conflito

- Uma camada inferior nunca altera silenciosamente uma superior.
- Se duas fontes de mesma autoridade discordarem, registre um conflito não resolvido.
- Não escolha a versão mais conveniente apenas para continuar escrevendo.
- Correções no manuscrito devem preservar a fonte superior sempre que possível.
- Se a intenção editorial exigir mudar uma fonte superior, trate isso como uma alteração de canon e faça análise de impacto.

## Autoridade global versus projeto

Regras globais definem processo e princípios compartilhados. O canon e as regras narrativas específicas de um livro pertencem ao projeto.

Uma regra global não deve inventar fatos narrativos. Uma regra específica do projeto pode especializar orientações editoriais genéricas, mas não pode violar regras de integridade do repositório.

## Alterações em andamento

`changes/active/` e `changes/archive/` são registros de trabalho e histórico, não novas camadas canônicas. Candidatos verificados só passam a ter a autoridade de seu destino quando consolidados por `$archive`. STATUS.md é orientador do estágio, não substitui fatos canônicos. Durante `$verify`, compare a base oficial com os candidatos de forma explícita e separada.
