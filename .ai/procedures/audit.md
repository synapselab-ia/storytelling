# Procedimento: audit

> Procedimento interno selecionado pelo agente. As regras da etapa pública em .ai/commands/ prevalecem sobre instruções operacionais de persistência deste procedimento. Antes de $archive, alterações propostas ou aplicadas são candidatas em changes/active/; não promova canon ou prosa aprovada.

**Objetivo:** encontrar inconsistências verificáveis sem substituir julgamento editorial.

- Determine escopo: cena, capítulo, arco ou livro. Carregue fontes superiores e dependências necessárias; informe o que não foi verificado.
- Execute `python tools/bookctl.py validate [slug]` se houver ambiente local; erros de estrutura não equivalem a erros semânticos de enredo.
- Compare canon, timeline, estado inicial/final, localização, relações, inventário, conhecimento, revelações, POV, causalidade e decisões pendentes com o texto/planejamento em questão.
- Para cada achado, indique ERROR (contradição demonstrável), WARNING (hipótese ou fragilidade a revisar), INFO (observação), fontes e proposta de resolução. Sem evidência suficiente, não declare erro objetivo.
- Não reescreva, não promova propostas, não corrija contradições silenciosamente.
- Se o usuário pedir o auditor externo explicitamente, siga tools/README.md; ele envia arquivos ao provedor e não é requisito para auditar na conversa.

**Saída:** relatório com escopo, evidências, gravidade, bloqueios e limitações. Declare ausência de erros apenas no escopo realmente verificado.
