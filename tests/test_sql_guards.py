import os,sys,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import postgres_mcp_server as server
class SQLGuardTests(unittest.TestCase):
    def test_multiple_statements_are_rejected(self):
        with self.assertRaises(ValueError):server.one_statement('SELECT 1; DROP TABLE example;')
    def test_read_tool_rejects_write_before_connecting(self):
        with patch.object(server,'db') as database:
            with self.assertRaises(ValueError):server.read_query('DELETE FROM example')
            database.assert_not_called()
    def test_administrative_ddl_is_rejected(self):
        with patch.object(server,'db') as database:
            for sql in ['DROP DATABASE example','ALTER ROLE example SUPERUSER','CREATE FUNCTION x() RETURNS int LANGUAGE SQL AS $$ SELECT 1 $$']:
                with self.assertRaises(ValueError):server.execute_sql(sql)
            database.assert_not_called()
    def test_write_requires_opt_in_before_connecting(self):
        with patch.dict(os.environ,{'GIS_MCP_ALLOW_WRITES':'0'}),patch.object(server,'db') as database:
            with self.assertRaises(PermissionError):server.execute_sql('DELETE FROM example')
            database.assert_not_called()
