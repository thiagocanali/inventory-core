# InventoryCore
API de estoque transacional para lojas de eletrônicos. Fase 02: bootstrap.

## Executar
Copie `.env.example` para `.env` e execute `docker compose up --build -d`.
Swagger: http://localhost:8000/docs (disponível somente em `development`). Health: `/health/live` e `/health/ready`.
Em ambientes diferentes de `development`, defina `ENVIRONMENT` e `DATABASE_URL`; sem a URL do banco, a aplicação não inicia.
O banco não é exposto no host pelo Compose. Para testes locais, configure um PostgreSQL de testes separado e `DATABASE_URL` correspondente. Instale o ambiente reproduzível com `uv sync --locked --extra dev` e execute `uv run --locked ruff check .` e `uv run --locked pytest`.
O teste de readiness exige PostgreSQL real. As credenciais de exemplo são apenas para desenvolvimento.

## Escopo atual
Não há CRUD, autenticação ou migrations de domínio nesta fase. Veja `docs/architecture.md` e `ROADMAP.md`.
