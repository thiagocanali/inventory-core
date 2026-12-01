# Domain persistence

Eight SQLAlchemy models share the declarative metadata. Foreign keys prevent
orphan references; unique SKU, category name and user email protect identifiers.
Inventory has exactly one possible row per product and nonnegative quantities.
Order items preserve unit prices and require positive quantities. Order keys are
unique per actor. Monetary fields use Numeric(12, 2), not floating point.

Stock movements record signed deltas. Append-only behavior, atomic stock updates,
order cancellation and normalization of identifiers remain service-layer work;
the current schema alone does not guarantee those cross-row invariants.
Alembic migration and PostgreSQL integration tests are required before release.
