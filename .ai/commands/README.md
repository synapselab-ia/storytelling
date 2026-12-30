# Comandos narrativos

Os comandos com prefixo `$` são convenções de conversa portáveis, não executáveis de terminal nem extensões nativas instaladas automaticamente. Um agente que lê START_HERE.md deve interpretar estes comandos, inclusive com pedidos em linguagem natural.

## Sintaxe

`$comando [projeto] [alvo/objetivo] [restrições]`

O projeto é o slug de `projects/<slug>/`. Reutilize uma seleção inequívoca da sessão; se houver um único livro, pode selecioná-lo explicitamente na resposta. Com vários livros e sem seleção clara, pergunte. Nunca use conteúdo de outro livro para preencher lacunas. `$new` é a exceção: cria uma nova seleção.

| Comando | Resultado | Procedimento |
|---|---|---|
| `$new` | Novo livro isolado | [new.md](new.md) |
| `$explore` | Alternativas e recomendações | [explore.md](explore.md) |
| `$worldbuild` | Universo e regras | [worldbuild.md](worldbuild.md) |
| `$character` | Personagens e relações | [character.md](character.md) |
| `$plot` | Premissa, causalidade e arcos | [plot.md](plot.md) |
| `$outline` | Plano executável de capítulos/cenas | [outline.md](outline.md) |
| `$write` | Prosa da cena ou capítulo | [write.md](write.md) |
| `$review` | Edição literária | [review.md](review.md) |
| `$audit` | Relatório de continuidade | [audit.md](audit.md) |
| `$canon` | Consolidação de decisões | [canon.md](canon.md) |
| `$resume` | Retomada do próximo passo | [resume.md](resume.md) |

## Contrato comum

1. Leia as regras globais e o procedimento do comando. Para livro existente, leia PROJECT.md, STATUS.md, adaptadores locais e regras específicas obrigatórias.
2. Carregue apenas os arquivos necessários, exceto quando a auditoria exigir escopo maior. Identifique o capítulo/cena, estado e dependências relevantes. Um context pack ajuda, mas não substitui leitura obrigatória.
3. Execute a tarefa; se faltar decisão material, apresente opções e recomendação em um único bloco. Evite aprovações de microdetalhes já delegados ou explicitamente adaptáveis.
4. Separe proposta, decisão aprovada, rascunho, texto aceito e conteúdo derivado. Pedido genérico de explorar/criar alternativas não é aprovação de fatos centrais. Pedido explícito que fixa um fato pode ser aprovação desse fato, respeitando conflitos e impactos. Não promova rascunhos automaticamente.
5. Se houver alterações autorizadas, salve na fonte apropriada, registre decisões relevantes e atualize STATUS.md quando o estágio/próximo passo mudar. Não duplique fatos em várias fontes. Verifique o diff e preserve mudanças alheias.
6. Valide conforme o escopo. Informe projeto, resultado produzido, arquivos modificados, pendências bloqueantes e verificações realmente feitas. Se não houver acesso de escrita, entregue a proposta e diga que não foi persistida.
7. Quando a operação envolver publicação, envio de texto para API externa ou custo adicional, não a confunda com execução local. A auditoria por IA pode ser feita no próprio agente sem chamar o auditor externo.

## Modos de trabalho

- Exploração: sem compromisso de canon; notas úteis ficam em `story/DECISIONS_PENDING.md` ou `story/proposals/`, marcadas como propostas.
- Produção: liberdade criativa nos detalhes delegados, com fidelidade às decisões aprovadas.
- Consolidação: mudanças relevantes exigem aprovação explícita e análise de impacto.
- Retomada: não reiniciar um livro consolidado nem avançar por conta própria para outra etapa.

Exemplos:

- `$explore o-futuro-onde-te-perco caso clínico do capítulo 1`
- `$outline meu-romance capítulo 3`
- `$write meu-romance capítulo 3`
- `$review capítulo 3, apenas diagnóstico`
- `$audit capítulo 3, continuidade e revelações`
- `$canon aprovo a opção B discutida acima`
- `$resume o-futuro-onde-te-perco`
