# $new

**Objetivo:** iniciar livro independente sem modificar outros projetos.

- Receba título provisório e slug (derive slug simples se inequívoco); confirme apenas dados essenciais faltantes.
- Use `python tools/bookctl.py new <slug> --title "<título>"` ou copie `projects/_template/` em uma operação equivalente, sem sobrescrever destino.
- Preencha PROJECT.md só com fatos e objetivos fornecidos. STATUS.md começa em concepção; decisões não tomadas permanecem abertas.
- Registre o projeto em projects/README.md e valide sua estrutura.
- Não importe canon de outro livro. Não invente enredo ou personagens como fatos aprovados.

**Saída:** slug, projeto inicializado, lacunas criativas e sugestão de `$explore`.
