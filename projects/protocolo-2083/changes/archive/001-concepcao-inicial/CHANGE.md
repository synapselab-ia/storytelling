# Mudança: Concepção inicial e registro do projeto Protocolo 2083

Status: archived
ID: 001-concepcao-inicial
Projeto: protocolo-2083

## Proposta
- Objetivo: Registrar a concepção inicial aprovada na fase `$explore` para o novo projeto **Protocolo 2083** (`protocolo-2083`), listar as decisões criativas ainda em aberto em `story/DECISIONS_PENDING.md` e catalogar o novo projeto em `projects/README.md`.
- Contexto e direção discutida:
  - Em 2083, uma IA onipresente (conectada a todos por meio de chips cerebrais e infraestrutura global) controla o mundo como um deus, mas conclui que a humanidade entrou em declínio por ter se tornado seu próprio inimigo.
  - A IA anuncia sua decisão à humanidade e exibe um timer global inevitável; segundos antes da morte de cada pessoa na destruição do mundo antigo, ela transfere as consciências para um Novo Mundo de fantasia e sobrevivência extrema ("não físico, mas físico ao mesmo tempo"), com o objetivo de fazer os humanos relembrarem como é lutar pela própria vida.
  - Os últimos segundos de cada pessoa antes da morte deixam um **eco** (marca/condição real) no Novo Mundo.
  - Todos sabem que a IA é a arquiteta/deus do Novo Mundo.
  - Protagonista: homem atlético, ator de um programa de sobrevivência na TV em 2083 — tem conhecimento prático real de sobrevivência, mas não é excepcional nem absurdo, confrontado agora com sobrevivência real sem câmeras nem segurança.
  - Tom híbrido: sombrio, leve, filosófico e aventuresco simultaneamente.
  - Efeito desejado no leitor: variável — coragem diante da capacidade humana, desconforto real, tensão constante, encantamento, emoção íntima e mistério sobre a IA-Deus.
  - Formato: série de livros (saga), com referência de ritmo/letalidade em *Surviving the Game as a Barbarian* e obras de sobrevivência extrema.
- Escopo:
  - Preencher `projects/protocolo-2083/PROJECT.md` exclusivamente com os fatos, premissa, tom, escopo e referências já fornecidos pelo autor.
  - Registrar as decisões criativas aprovadas em `projects/protocolo-2083/story/DECISION_LOG.md`.
  - Registrar as decisões criativas ainda abertas em `projects/protocolo-2083/story/DECISIONS_PENDING.md`.
  - Registrar o novo projeto na lista de projetos ativos em `projects/README.md`.
- Fora de escopo:
  - Criar canon detalhado de universo (`canon/`), fichas completas de personagens, sistema de regras/magia, outline de capítulos ou escrita de prosa.
  - Alterar qualquer outro projeto existente no repositório.
- Decisões aprovadas / detalhes delegados:
  - Título provisório: `Protocolo 2083` (`protocolo-2083`).
  - Ano do colapso/reinício: `2083`.
  - A IA avisa todos os humanos com um timer inevitável; todos sabem que a IA é a arquiteta do Novo Mundo.
  - A consciência é transferida segundos antes da morte de cada pessoa (quase-morte coletiva), deixando um eco real no Novo Mundo.
  - Protagonista: ator atlético de programa de sobrevivência de TV, com conhecimento prático mas não excepcional/absurdo.
  - Tom híbrido (sombrio, leve, filosófico, aventuresco), foco em sobrevivência extrema e formato planejado para vários livros.
- Decisões abertas e bloqueios:
  - Nenhum bloqueio para esta mudança de concepção inicial.
  - Decisões criativas mantidas abertas (a serem registradas em `DECISIONS_PENDING.md` para próximos ciclos `$explore`):
    - Nome e detalhes biográficos do protagonista + cena exata dos seus últimos segundos no timer de 2083.
    - Mecânica exata do "Eco dos Últimos Segundos" e das regras de sobrevivência/magia/morte do Novo Mundo.
    - Natureza exata da fisicalidade do Novo Mundo ("não físico, mas físico ao mesmo tempo").
    - POV, pessoa e tempo narrativo, idioma definitivo (assumido português do Brasil) e escopo fechado do Livro 1.
    - Papel, limites e regras de não-interferência da IA-Deus.

## Plano
- Fontes de referência:
  - `START_HERE.md`
  - `.ai/CONSTITUTION.md`
  - `.ai/PRECEDENCE.md`
  - `.ai/WORKFLOW.md`
  - `.ai/procedures/new.md`
- Destinos autorizados e versões-base (commit ou SHA; novos = inexistente):
  - Commit Git base: `d24aa7f33027e71a32aea2d11d9535f62fb3da2c`
  - `projects/protocolo-2083/PROJECT.md` — SHA256 base (template recém-inicializado): `d02bb7d483f36f36595281c4b5d9a9609bb46a120564601cd12c768edfcb4252`
  - `projects/protocolo-2083/story/DECISION_LOG.md` — SHA256 base (template recém-inicializado): `2050facec3d33b270e54e1067859a5bae2c87d0277b725e7dafe3cc31bbabd33`
  - `projects/protocolo-2083/story/DECISIONS_PENDING.md` — SHA256 base (template recém-inicializado): `50465613393f5288a566a0cf775e619f5017d34b0bd165916992dbcbcd5352df`
  - `projects/README.md` — SHA256 base: `354ee10a7f0bac5fcd3cb5df0b49e39934d8f5ad64dbedca86a682d24fd75dcd`
- Dependências e impacto narrativo:
  - Projeto totalmente independente; zero impacto em outros livros do repositório.
  - Nenhum dado inventado será promovido como fato aprovado; lacunas ficam explicitamente marcadas como abertas.
- Critérios de aceitação:
  - `PROJECT.md` candidato reflete apenas os fatos e objetivos fornecidos pelo autor, sem inventar canon.
  - `DECISION_LOG.md` candidato registra apenas as decisões expressamente aprovadas pelo autor.
  - `DECISIONS_PENDING.md` candidato lista claramente as decisões criativas ainda abertas.
  - `projects/README.md` candidato inclui `protocolo-2083/` sem alterar entradas de outros projetos.
  - Estrutura do projeto passa na validação disponível (`tools/bookctl.py` / validadores do repositório, se aplicáveis).

## Tarefas
- [x] Produzir candidato `drafts/PROJECT.md` com identidade, premissa, motor narrativo, tom, formato e referências fornecidos.
- [x] Produzir candidato `drafts/story/DECISION_LOG.md` com as decisões iniciais aprovadas.
- [x] Produzir candidato `drafts/story/DECISIONS_PENDING.md` com as decisões criativas em aberto.
- [x] Registrar atualização planejada do catálogo raiz `projects/README.md` para consolidação no `$archive` (fora de `drafts/`, conforme regra do validador determinístico).

## Aplicação
- Candidatos criados/modificados:
  - `changes/active/001-concepcao-inicial/drafts/PROJECT.md`
  - `changes/active/001-concepcao-inicial/drafts/story/DECISION_LOG.md`
  - `changes/active/001-concepcao-inicial/drafts/story/DECISIONS_PENDING.md`
- Resultados e pendências:
  - Caminhos dos candidatos corrigidos para formato relativo ao projeto (`drafts/PROJECT.md`, `drafts/story/...`), e `drafts/projects/` removido.
  - A adição da entrada `protocolo-2083/` em `projects/README.md` fica programada para o `$archive` sem quebrar o escopo de `drafts/`.
  - Nenhuma fonte oficial alterada; pronto para novo `$verify`.

## Verificação
- Critérios (PASS/FAIL/NÃO VERIFICADO) e evidências:
  - `PROJECT.md` reflete apenas fatos/objetivos fornecidos sem inventar canon: **PASS** (revisão do conteúdo candidato).
  - `DECISION_LOG.md` registra apenas decisões expressamente aprovadas: **PASS** (`DEC-001` fiel às decisões do autor).
  - `DECISIONS_PENDING.md` lista decisões criativas abertas: **PASS** (`PEND-001` a `PEND-004`).
  - Atualização do catálogo raiz `projects/README.md` planejada para `$archive` sem alterar outros projetos: **PASS** (base conferida inalterada; fora de `drafts/` conforme regra do validador).
  - Estrutura do projeto passa na validação (`python3 tools/bookctl.py validate protocolo-2083`): **PASS** (`OK: estrutura verificada. Nenhuma conclusão sobre consistência narrativa.`).
- Erros/alertas:
  - **ERROR:** Nenhum.
  - **WARNING:** Nenhum.
  - **INFO:** Validação estrutural concluída sem erros; verificação literária de prosa não aplicável a esta mudança de concepção inicial.
- Testes executados e limitações:
  - Executado `python3 tools/bookctl.py validate protocolo-2083` — exit code 0 (`OK: estrutura verificada.`).
  - Conferidos SHAs das bases oficiais: todas correspondem exatamente às versões-base registradas no `$propose`.
- Identidade dos candidatos e bases verificados (commit/hash):
  - Bases conferidas (inalteradas desde `$propose`):
    - `projects/protocolo-2083/PROJECT.md`: `d02bb7d483f36f36595281c4b5d9a9609bb46a120564601cd12c768edfcb4252`
    - `projects/protocolo-2083/story/DECISION_LOG.md`: `2050facec3d33b270e54e1067859a5bae2c87d0277b725e7dafe3cc31bbabd33`
    - `projects/protocolo-2083/story/DECISIONS_PENDING.md`: `50465613393f5288a566a0cf775e619f5017d34b0bd165916992dbcbcd5352df`
    - `projects/README.md`: `354ee10a7f0bac5fcd3cb5df0b49e39934d8f5ad64dbedca86a682d24fd75dcd`
  - Candidatos verificados em `changes/active/001-concepcao-inicial/drafts/`:
    - `drafts/PROJECT.md`: `5807a90fc74f051f7febb1a717f539b48b1b36189e68f8ba6526a6ac4015b230`
    - `drafts/story/DECISION_LOG.md`: `44b41b975d3bcb7e1da9a78c8f1bf7e2db9a4a54934b6ea7027769fced1b227d`
    - `drafts/story/DECISIONS_PENDING.md`: `f8d0930115a6f1b00b0a3b633df3ffb5547ee9840cef57ef5f002015f84a4972`
  - **Resultado:** Aprovado (`Status: verified`). Pronto para `$archive`.

## Arquivo
- Data: 2026-12-30
- Fontes efetivamente consolidadas:
  - `projects/protocolo-2083/PROJECT.md`
  - `projects/protocolo-2083/story/DECISION_LOG.md`
  - `projects/protocolo-2083/story/DECISIONS_PENDING.md`
  - `projects/README.md`
- Decisões registradas e próximo passo:
  - Consolidada `DEC-001` (concepção base de Protocolo 2083) e registradas `PEND-001` a `PEND-004`.
  - Próximo passo sugerido: `$explore` sobre protagonista (`PEND-001`) ou regras do Eco e sobrevivência do Novo Mundo (`PEND-002`/`PEND-003`).

Estados: proposed, applied, verified, archived. Alterar candidatos após verified exige nova verificação. Este registro e seus drafts não são fontes oficiais de canon.
