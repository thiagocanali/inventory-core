# Roadmap

- [x] 01 Arquitetura proposta
- [ ] 02 Bootstrap (aguardando CI e merge)
- [ ] 03 Models e Alembic
- [ ] 04 Autenticação
- [ ] 05 Categorias
- [ ] 06 Produtos
- [ ] 07 Clientes
- [ ] 08 Estoque
- [ ] 09 Pedidos
- [ ] 10 Concorrência
- [ ] 11 Cancelamentos
- [ ] 12 Relatórios
- [ ] 13 Testes e segurança
- [ ] 14 CI e documentação
- [ ] 15 Entrega

Phase 03 verification (PR #3): PostgreSQL 16 disposable tests cover real commit/rollback, negative inventory atomicity, duplicate order idempotency and concurrent conditional stock updates. GitHub Actions run 46604057892: 11 tests passed, Python coverage 100% of 127 measured statements, Docker build passed. This is a statement-level snapshot; it does not certify all business flows or production readiness.

PR #2: readiness HTTP coberto por mocks isolados e PostgreSQL efêmero em GitHub Actions. Nenhuma migration ou dado remoto alterado.
