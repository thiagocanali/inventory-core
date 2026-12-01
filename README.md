# InventoryCore

Backend em Python, FastAPI e PostgreSQL para evolução de operações de estoque.
**Estado:** fundação e demonstração técnica; não é PDV ou gestão comercial pronto para produção.

## Funcionalidades verificadas

- Página institucional pública em `/` e documentação FastAPI em `/docs`.
- `/health/live` sem dependência de banco e `/health/ready` com verificação PostgreSQL.
- Modelos SQLAlchemy para usuários, clientes, categorias, produtos, saldos, pedidos, itens e movimentos, com chaves estrangeiras, constraints e identificadores únicos.
- Limites transacionais com `unit_of_work()`, incluindo rollback em exceções.
- Testes PostgreSQL 16 descartável: commit, rollback, estoque negativo, chave de idempotência duplicada e atualizações concorrentes condicionais.

**Ainda não implementados:** autenticação real, CRUD comercial, serviços de pedido/estoque completos, cancelamentos e migrations Alembic de domínio. A existência de modelos não significa que tabelas tenham sido aplicadas a qualquer banco remoto.

## Desenvolvimento local

Copie `.env.example` para um arquivo `.env` **local e não versionado**. Execute `docker compose up --build -d`.
A API fica em `http://localhost:8000/docs`. O Compose não expõe o banco no host.
As credenciais de exemplo são destinadas exclusivamente ao desenvolvimento; não as reutilize em produção.

Para a suíte Python, instale `pip install -e '.[dev]'`, execute `ruff check .` e `pytest`. Os testes transacionais PostgreSQL exigem o serviço efêmero da CI (o teste pula fora desse ambiente, em vez de tocar em uma base remota). Consulte `docs/transactions.md`.

## Verificação de CI

GitHub Actions [#46604439113](https://github.com/thiagocanali/inventory-core/actions/runs/46604439113): Ruff, 11 casos `pytest`, PostgreSQL 16 descartável e build Docker aprovados. A cobertura instrumentada registrou 127/127 instruções (100%) nesse commit. Isso **não** certifica cobertura de todas as regras de negócio ou prontidão de produção.

Consulte `ROADMAP.md`, `docs/domain.md` e `docs/transactions.md` para o trabalho ainda pendente.

## Testes de prontidão (PR #2)

`pytest -m 'not integration'` valida contratos sem abrir conexão real; `pytest -m integration` valida uma conexão real somente no PostgreSQL 16 efêmero da GitHub Actions com URL CI estritamente permitida. O CI executa ambos com `coverage.py` e falha abaixo de 70% de statement coverage. Não usar bancos remotos para a suíte.
