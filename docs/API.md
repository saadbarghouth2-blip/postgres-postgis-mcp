# Detailed tool API

Arguments shown below are the exact Python signatures exported through MCP. Paths refer to the server computer. User-supplied names, queries and paths should be inspected before use. MCP clients receive structured argument schemas automatically.

## `connection_status`

```python
connection_status() -> dict
```

Verify the configured PostgreSQL identity, database and PostGIS extension.

## `list_databases`

```python
list_databases() -> dict
```

List database names and ownership from the local PostgreSQL cluster.

## `list_schemas`

```python
list_schemas() -> dict
```

List application schemas in the configured database.

## `list_tables`

```python
list_tables(schema_name: str | None=None) -> dict
```

List table/view names, relation types and approximate row counts.

## `describe_table`

```python
describe_table(schema_name: str, table_name: str) -> dict
```

Read columns, defaults, indexes and constraints for one exact table.

## `list_spatial_tables`

```python
list_spatial_tables() -> dict
```

List PostGIS geometry and geography columns and their CRS identifiers.

## `read_query`

```python
read_query(query: str, parameters: list | None=None, max_rows: int=100) -> dict
```

Run one SELECT/WITH/SHOW/EXPLAIN in a read-only transaction; return at most 1000 rows.

## `sample_table`

```python
sample_table(schema_name: str, table_name: str, limit: int=20) -> dict
```

Read a bounded sample from an exact table with safely quoted identifiers.

## `execute_sql`

```python
execute_sql(statement: str, parameters: list | None=None) -> dict
```

Commit one explicit user-requested data/schema change. Do not use for role, security or server administration.
