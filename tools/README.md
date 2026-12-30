# Ferramentas narrativas

## CLI local (Python 3.10+, biblioteca padrão)

Execute a partir da raiz. Nenhum destes comandos chama APIs externas.

```sh
python tools/bookctl.py list
python tools/bookctl.py new meu-romance --title "Meu romance"
python tools/bookctl.py status meu-romance
python tools/bookctl.py change meu-romance
python tools/bookctl.py change meu-romance --new sistema-de-magia
python tools/bookctl.py context meu-romance --command apply --change
python tools/bookctl.py context meu-romance --command apply --procedure write --include story/briefs/CHAPTER_01.md
python tools/bookctl.py context meu-romance --command verify --procedure audit --all-sources
python tools/bookctl.py validate
python tools/bookctl.py validate meu-romance
python -m unittest discover -s tools/tests -v
```

`context` carrega regras globais, PROJECT.md, STATUS.md, adaptadores do livro e arquivos solicitados. Adicione todos os arquivos exigidos pelo projeto e pela tarefa usando --include; a ferramenta não decide relevância semântica. Com --all-sources, inclui Markdown recursivo de canon, story, editorial e manuscript (inclusive rascunhos rotulados pelas fontes); exclui generated, tests e changes. Use --change explicitamente para anexar o registro e os candidatos Markdown da alteração ativa, rotulados como não canônicos. --procedure carrega um procedimento interno quando necessário. O resultado é derivado e não é fonte de verdade. Redirecione para um arquivo em generated/ se necessário.

`validate` verifica presença/estrutura dos documentos, camadas, catálogo e registros de mudança (uma ativa, estados válidos e caminhos candidatos). Erro estrutural retorna código 1. Não valida automaticamente fatos em prosa, timeline, POV, conhecimento ou revelações; esses exigem leitura contextual ou futuros dados estruturados com schemas e testes próprios. Um resultado OK não significa que um romance não possui furos.

`new` copia o template, preenche a identidade básica e registra o livro em projects/README.md. Não sobrescreve destino existente. Não registra um cânone inventado.

`change` consulta o estado ativo ou inicializa um esqueleto de CHANGE.md e drafts/ com --new. O agente completa o registro e atualiza STATUS.md. O utilitário não aprova nem arquiva automaticamente; o fluxo público de cinco etapas governa isso.

## Auditor semântico externo (opcional)

O auditor legado continua disponível, agora com seleção de livro e leitura recursiva de fontes (sem generated/tests). Selecione o projeto explicitamente quando houver mais de um.

```sh
python -m pip install google-genai
# Configure GEMINI_API_KEY e, se necessário, GEMINI_AUDITOR_MODEL no ambiente.
python auditor.py --project o-futuro-onde-te-perco
```

ATENÇÃO: executar auditor.py transmite o contexto narrativo ao Gemini e pode consumir a franquia/custos da API. Só execute quando isso estiver autorizado. Ele não altera arquivos canônicos. Os ERROR/WARNING/INFO emitidos pela IA são achados para verificação humana, não resultados determinísticos. Disponibilidade e modelo dependem da configuração do provedor. O workflow legado é de acionamento manual.

## Próxima camada

Schemas e validadores objetivos de referências, timeline, conhecimento, revelações e estado são uma evolução separada. Não exigem migração dos livros existentes nesta versão.
