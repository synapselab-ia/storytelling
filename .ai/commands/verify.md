# $verify

**Finalidade:** testar a alteração aplicada, sem promovê-la ao canon.

1. Exija uma alteração ativa com Status: applied (ou verified, para nova conferência), todas as tarefas obrigatórias concluídas e critérios registrados. Se faltar aplicação, indique a pendência, não declare verificado.
2. Confira cada candidato contra a proposta e a base oficial relevante. Leia as versões aprovadas e a sobreposição candidata nos destinos previstos, sem confundir ambas. Verifique se a versão-base ainda corresponde às fontes atuais e se todos os destinos são autorizados.
3. Selecione procedimentos de revisão literária e auditoria de continuidade. Verifique causalidade, POV, voz, conhecimento, revelações, estado, temporalidade, consistência com regras do universo e demais critérios aplicáveis; não invente um requisito fora de escopo.
4. Quando houver ambiente local, execute `python tools/bookctl.py validate <slug>` e os testes pertinentes. Validação de estrutura não é teste semântico. Registre o que realmente foi executado; não faça chamadas externas sem autorização.
5. Registre em CHANGE.md cada critério com PASS/FAIL/NÃO VERIFICADO e evidência. Classifique achados como ERROR (bloqueante demonstrável), WARNING (fragilidade a avaliar), INFO. Se houver ERROR, critério obrigatório pendente ou bloqueio não resolvido, mantenha Status: applied e indique retorno a $apply (ou $propose se exigir mudança de escopo).
6. Se aprovado, registre a revisão/identidade verificável dos candidatos (commit ou hashes) e dos arquivos-base relevantes, marque Status: verified e atualize STATUS.md. Qualquer edição posterior dos candidatos invalida o resultado e exige nova $verify.

**Resultado:** relatório de verificação no próprio CHANGE.md. Somente alterações verified podem seguir para $archive.
