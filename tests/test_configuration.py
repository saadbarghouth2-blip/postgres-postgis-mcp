import os,sys,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import local_service_credentials as config
class ConfigurationTests(unittest.TestCase):
    def test_environment_overrides_local_credentials(self):
        with patch.object(config,'load_settings',return_value=config.DEFAULTS),patch.object(config,'load_secrets',return_value={'postgres':{'password':'local-fixture'}}),patch.dict(os.environ,{'PGPASSWORD':'environment-fixture','PGDATABASE':'example_database','PGPORT':'5544'},clear=True):
            result=config.service_config('postgres')
            self.assertEqual(result['password'],'environment-fixture')
            self.assertEqual(result['dbname'],'example_database')
            self.assertEqual(result['port'],5544)
    def test_geoserver_url_is_configurable(self):
        with patch.object(config,'load_settings',return_value=config.DEFAULTS),patch.object(config,'load_secrets',return_value={}),patch.dict(os.environ,{'GEOSERVER_URL':'https://example.com/geoserver'},clear=True):
            self.assertEqual(config.service_config('geoserver')['url'],'https://example.com/geoserver')
