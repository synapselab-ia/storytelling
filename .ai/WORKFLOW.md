# Global Workflow

O ciclo público do Storytelling é `$explore → $propose → $apply → $verify → $archive`.
Leia o catálogo em .ai/commands/README.md e a etapa solicitada. Os procedimentos literários especializados em .ai/procedures/ são selecionados internamente pelo agente, sem novos comandos para o autor.

## 1. Seleção e contexto

Identifique o livro e leia PROJECT.md, STATUS.md, adaptadores locais e fontes obrigatórias. Em livro novo, não importe canon de projeto existente. Se houver uma mudança ativa, recupere seu CHANGE.md. Carregue apenas o contexto necessário à tarefa, exceto quando a verificação ampla exigir mais.

## 2. Alterações isoladas

O livro permanece dividido em canon/, story/, editorial/, manuscript/, generated/ e tests/. Mudanças em discussão/aplicação ficam em changes/active/<id>/, com CHANGE.md e drafts/ espelhando os destinos autorizados. Uma mudança ativa por livro por padrão. Não é necessário criar essas pastas em livros existentes antes da primeira proposta.

- Explore: alternativas, sem alterar fonte aprovada.
- Propose: objetivos, decisões, impacto, critérios, tarefas e baseline.
- Apply: execução da proposta expressamente autorizada, em candidatos.
- Verify: verificação dos candidatos e da base; não publicar.
- Archive: promoção dos resultados verificados e registro histórico em changes/archive/<id>/.

Não pule etapas nem valide trabalho que não foi feito. Não trate decisões de brainstorming ou drafts como canon. O registro de mudanças é operacional, não fonte narrativa de autoridade. STATUS.md pode ser atualizado durante o ciclo para retomar o trabalho; não registra candidato como fato aprovado.

## 3. Regras de qualidade

Preserve timeline, POV, conhecimento, revelações, estado, relações, causalidade e voz. Se houver conflito entre a proposta e canon, use PRECEDENCE.md, identifique o impacto e solicite decisão se for relevante/fora de escopo. Detalhes explicitamente delegados não requerem aprovações repetitivas.

Quando existirem validadores para a tarefa, execute-os. Diferencie:

- ERROR: inconsistência demonstrável ou regra bloqueante;
- WARNING: suspeita semântica/editorial que requer julgamento;
- INFO: observação não bloqueante.

Não confunda teste estrutural e verificação literária. Registre escopo e limitações reais.

## 4. Continuidade e arquivos

O Git é a fonte persistente. Cada mudança deve registrar o que está aprovado, o que está em candidatura, quais arquivos serão afetados e seu próximo passo. Nunca substitua uma fonte alterada desde a base sem reconciliar e verificar. Antes de arquivar, confira se os candidatos ainda são os verificados. Não inicie outra mudança por conta própria.
