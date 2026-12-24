import asyncio,importlib,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/'src'))
class CatalogueTests(unittest.TestCase):
    def test_tools_register_without_a_live_service(self):
        module=importlib.import_module('postgres_mcp_server')
        tools=asyncio.run(module.mcp.list_tools())
        self.assertEqual(len(tools),9)
        self.assertEqual(len({tool.name for tool in tools}),len(tools))
