# Storytelling: fluxo de trabalho

Cinco comandos de conversa inspirados no ciclo do OpenSpec. São portáveis entre GPT, Gemini e outros agentes que leiam START_HERE.md. Não são a instalação do pacote OpenSpec nem extensões nativas automáticas.

| Comando | Resultado |
|---|---|
| [$explore](explore.md) | Investigar e discutir uma ideia ou alteração; não alterar fontes aprovadas. |
| [$propose](propose.md) | Registrar uma proposta, critérios de aceitação, escopo e tarefas. |
| [$apply](apply.md) | Executar a proposta autorizada, mantendo as alterações como candidatas. |
| [$verify](verify.md) | Verificar qualidade, continuidade e aderência à proposta. |
| [$archive](archive.md) | Promover o conteúdo verificado, registrar decisões e arquivar a mudança. |

## Sintaxe

`$comando [projeto] [mudança ou objetivo] [restrições]`

Um projeto é um slug em projects/. Se houver uma seleção inequívoca na conversa, reutilize-a; se só houver um livro, pode selecioná-lo informando qual. Com diversos livros e sem seleção inequívoca, pergunte. Pedido de uma história nova nunca deve ser interpretado como alteração de um livro existente.

- `$explore Quero criar uma história de fantasia`: explorar um livro novo sem tocar nos existentes.
- `$propose`: registrar a direção discutida e as tarefas de uma única mudança; permite criar a estrutura vazia de um novo livro se esse for o pedido.
- `$apply`: executar exatamente a proposta registrada, inclusive quando a retoma de outro chat.
- `$verify`: verificar todo o escopo da mudança aplicada.
- `$archive`: consolidar a mudança verificada e concluir. Não iniciar outra mudança.

## O agente seleciona o procedimento interno automaticamente

Os procedimentos em [../procedures/](../procedures/) são ferramentas de trabalho, não comandos que o autor precisa escolher:

| Tipo de trabalho | Procedimento |
|---|---|
| Novo projeto, retomada, exploração | new, resume, explore |
| Universo, personagens, trama | worldbuild, character, plot |
| Planejamento de capítulo/cena e escrita | outline, write |
| Revisão editorial e continuidade | review, audit |
| Consolidação e decisões oficiais | canon |

Podem ser combinados livremente dentro da etapa apropriada. A etapa pública governa aprovação, persistência e autoridade; o procedimento interno governa qualidade narrativa. Se o procedimento mencionar alteração de arquivo-fonte ou aprovação, aplique a regra de staging do ciclo.

## Contrato comum

1. Leia a constituição, a precedência, o workflow e a etapa solicitada; para livro existente, leia PROJECT.md, STATUS.md e adaptadores locais, além das fontes obrigatórias.
2. Identifique a alteração ativa de forma inequívoca. Por padrão, um livro pode ter uma única alteração ativa; diferentes livros permanecem independentes.
3. Um ciclo tem escopo próprio. Não pule etapas, não avance para uma mudança diferente e não exija microaprovações de detalhes delegados. A invocação explícita da etapa autoriza o que ela descreve, não decisões materiais fora do escopo.
4. O autor decide escolhas criativas materiais. Se surgirem várias, reúna em uma consulta; se a proposta já as resolve, execute sem nova confirmação redundante.
5. Antes de arquivo, candidatos não prevalecem sobre canon, planejamento ou manuscrito aprovados. A verificação usa a combinação das fontes oficiais e do candidato, explicitamente rotulado.
6. Registre o progresso da alteração em CHANGE.md e o ponteiro/próximo passo em STATUS.md. Quando não houver acesso de escrita, entregue o resultado e diga que a persistência não ocorreu.
7. Use a auditoria ou revisão no próprio agente; API externa não é requisito e só deve ser usada se expressamente autorizada.

## Retomada entre conversas

Peça ao agente para acessar o repositório, ler START_HERE.md e selecionar o livro. Ele lê PROJECT.md, STATUS.md e a alteração ativa, se houver. Informe o último estado e o próximo comando, sem começar uma nova etapa automaticamente. O autor pode então invocar o comando desejado.

Os livros existentes não precisam ser migrados antecipadamente. A estrutura changes/ é criada quando a primeira mudança é proposta.
