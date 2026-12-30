# $propose

**Finalidade:** transformar a direção discutida em uma mudança delimitada e persistente.

1. Leia STATUS.md e qualquer mudança ativa. Se houver uma, refine a mesma proposta; não crie outra sem encerrá-la ou obter uma decisão explícita de abandono. Se o pedido for um livro novo, obtenha um slug/título provisório inequívocos e inicialize o template apenas se a criação do projeto foi solicitada/autorizada; se não, mantenha a proposta em conversa e peça a decisão necessária.
2. Use .ai/templates/CHANGE.md e crie `projects/<slug>/changes/active/<id>/CHANGE.md`. Use ID estável, curto, sem espaços. Marque Status: proposed.
3. Registre objetivo, escopo/não escopo, decisões já expressamente aprovadas, escolhas ainda abertas, fontes afetadas (caminhos), baseline da revisão e tarefas verificáveis. Para produção de prosa, inclua brief, POV, conhecimento, restrições de revelação, estados e regras editoriais relevantes; não replique todo o canon.
4. Registre quais arquivos podem ser criados/editados. Para cada fonte a substituir, preserve referência objetiva da versão-base (commit Git ou SHA de conteúdo), suficiente para conferir alterações concorrentes. Marque arquivos novos como inexistentes na base. Declare critérios de aceitação.
5. Se houver bloqueio material, agrupe questões e resolva antes de marcar a proposta pronta para aplicação. A proposta não é canon e não autoriza por si só inventar decisões.
6. Persista CHANGE.md e atualize o ponteiro em STATUS.md (proposta em andamento). Mostre o resumo ao autor.

**Resultado:** uma proposta com tarefas e critérios, aguardando $apply. Invocar $apply aprova sua execução nos limites descritos; não significa promover mudanças ao canon.
