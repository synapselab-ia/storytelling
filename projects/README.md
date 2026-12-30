# Projects

Cada subdiretório representa um livro independente.

## Projetos ativos

- `o-futuro-onde-te-perco/` — **O Futuro Onde Te Perco** *(título provisório)*. Romance contemporâneo/sobrenatural em pré-produção.
- `protocolo-2083/` — **Protocolo 2083** *(título provisório)*. Saga de ficção científica e fantasia de sobrevivência extrema em concepção.

## Regras

- Use um slug estável e curto para cada projeto.
- Nunca reutilize IDs, canon ou timeline entre livros sem uma decisão explícita de universo compartilhado.
- Cada projeto deve conter pelo menos `PROJECT.md` e `STATUS.md`.
- Use `projects/_template/` como referência ao iniciar um novo livro.

## Estrutura recomendada

```text
projects/<slug>/
├── PROJECT.md
├── STATUS.md
├── canon/
├── story/
├── editorial/
├── manuscript/
├── generated/
└── tests/
```

`canon/`, `story/` e `manuscript/` são conceitualmente diferentes. Não use manuscrito como banco de canon.


Mudanças operacionais usam `changes/active/<id>/` e `changes/archive/<id>/`, criados conforme a necessidade. O conteúdo de changes/ não é canon.
