# Estado da infraestrutura

## Entrega: comandos narrativos e ferramentas locais (2026-12-30)

### Diagnóstico

- A arquitetura global e o template existentes já separam canon, story, editorial, manuscript e conteúdo derivado.
- Havia um auditor semântico opcional, mas sua seleção estava fixada em um único livro; a leitura não incluía subdiretórios como canon/characters e story/briefs.
- O projeto existente possui regras próprias, outline de 40 capítulos e brief aprovado do primeiro capítulo. Nenhuma decisão narrativa foi reaberta nesta entrega.
- Schemas e validadores semânticos/determinísticos avançados eram uma previsão documentada, não uma premissa de funcionalidade implementada.

### Entregue

- Roteamento universal de 11 comandos de conversa e seus procedimentos;
- contrato de aprovação, estados de rascunho, consolidação, revisão e retomada;
- modelos compartilhados de brief e registro de decisão;
- CLI local para criar, listar, consultar, reunir contexto e validar estrutura;
- auditor externo opcional com seleção de livro e fontes Markdown recursivas;
- testes automatizados locais de inicialização, integridade estrutural e isolamento.

### Verificação

- Execute `python -m unittest discover -s tools/tests -v` e `python tools/bookctl.py validate`.
- Os testes locais não criam projetos reais no repositório nem chamam Gemini.
- O auditor externo não foi executado nesta entrega. Não há afirmação de ausência de erros no enredo do livro existente.
- Não foi necessária uma migração do projeto existente, e seus arquivos não foram alterados.

### Próximas evoluções opcionais

1. Exercitar os comandos na produção de capítulos reais e ajustar atritos do fluxo.
2. Estruturar fatos, eventos, conhecimento, revelações e estados quando a forma dos dados estiver clara.
3. Implementar os validadores narrativos objetivos sobre schemas e fixtures específicos, sem converter julgamentos literários em falsas certezas.
4. Avaliar adaptadores nativos por cliente, mantendo a fonte de verdade comum em .ai/commands/.


## Evolução: ciclo simplificado (2026-12-30)

- Os 11 antigos comandos foram convertidos em procedimentos internos; o catálogo público passou a ter cinco etapas, inspiradas no OpenSpec.
- Cada alteração tem CHANGE.md e candidatos isolados; a promoção para as fontes oficiais ocorre somente no arquivo, depois de verificação registrada e conferência da base.
- A CLI suporta consulta e inicialização de mudanças e anexação explicitamente rotulada de candidatos ao contexto. Não automatiza aprovação, promoção ou avaliação semântica.
- Os livros existentes não foram migrados ou editados. O auditor externo continua opcional.
