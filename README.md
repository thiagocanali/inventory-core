# InventoryCore

API de estoque transacional para lojas de eletrônicos. Fase 02 concluída; fase 03 (modelagem) planejada.

## Executar

Copie `.env.example` para `.env` e execute `docker compose up --build -d`.
Swagger: http://localhost:8000/docs. Health: `/health/live` e `/health/ready`.
O banco não é exposto no host pelo Compose. As credenciais de exemplo são apenas para desenvolvimento.

## Testar

Instale `pip install -e '.[dev]'` e execute `ruff check .`.
Configure um PostgreSQL de testes separado e `DATABASE_URL` apontando para ele.
- `pytest -m 'not integration'` — testes rápidos, sem PostgreSQL.
- `pytest -m integration` — integração com PostgreSQL real.
- `pytest` — suíte completa.

Consulte `docs/testing.md` para a diferença entre mocks e integração real.

## Escopo atual

Não há CRUD, autenticação ou migrations de domínio na `main`. Veja `docs/architecture.md` e `ROADMAP.md`.
