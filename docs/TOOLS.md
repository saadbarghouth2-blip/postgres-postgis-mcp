# PostgreSQL / PostGIS MCP tools

9 tools exposed over MCP stdio. Read results and exact object identifiers before changes.

| Tool | Purpose |
|---|---|
| `connection_status` | Verify the configured PostgreSQL identity, database and PostGIS extension. |
| `list_databases` | List database names and ownership from the local PostgreSQL cluster. |
| `list_schemas` | List application schemas in the configured database. |
| `list_tables` | List table/view names, relation types and approximate row counts. |
| `describe_table` | Read columns, defaults, indexes and constraints for one exact table. |
| `list_spatial_tables` | List PostGIS geometry and geography columns and their CRS identifiers. |
| `read_query` | Run one SELECT/WITH/SHOW/EXPLAIN in a read-only transaction; return at most 1000 rows. |
| `sample_table` | Read a bounded sample from an exact table with safely quoted identifiers. |
| `execute_sql` | Commit one explicit user-requested data/schema change. Do not use for role, security or server administration. |

## Read-only operations

`connection_status`, `describe_table`, `list_databases`, `list_schemas`, `list_spatial_tables`, `list_tables`, `read_query`, `sample_table`

All other operations require `GIS_MCP_ALLOW_WRITES=1`.
