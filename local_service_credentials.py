"""Environment configuration and optional current-user Windows credential storage."""
import json, os
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SETTINGS=Path(os.environ.get('GIS_MCP_SETTINGS',str(ROOT/'local-service-settings.json')))
SECRET_FILE=Path(os.environ.get('APPDATA',str(Path.home()/'.config')))/'GIS-MCP'/'local-services.dpapi'
DEFAULTS={'geoserver':{'url':'http://localhost:8080/geoserver','username':'admin'},
          'postgres':{'host':'localhost','port':5432,'dbname':'postgres','user':'postgres'}}

def load_settings():
    result={k:v.copy() for k,v in DEFAULTS.items()}
    if SETTINGS.exists():
        for name,values in json.loads(SETTINGS.read_text(encoding='utf-8')).items():
            if name in result:
                result[name].update(values)
    return result

def load_secrets():
    if os.name!='nt' or not SECRET_FILE.exists():
        return {}
    import win32crypt
    try:
        _,raw=win32crypt.CryptUnprotectData(SECRET_FILE.read_bytes(),None,None,None,0)
        return json.loads(raw.decode('utf-8'))
    except Exception:
        return {}

def save_secrets(data):
    if os.name!='nt':
        raise RuntimeError('Encrypted credential storage is Windows-only. Use environment variables on other systems.')
    import win32crypt
    encrypted=win32crypt.CryptProtectData(json.dumps(data).encode('utf-8'),'GIS MCP local services',None,None,None,0)
    SECRET_FILE.parent.mkdir(parents=True,exist_ok=True)
    temporary=SECRET_FILE.with_suffix('.tmp')
    temporary.write_bytes(encrypted)
    os.replace(temporary,SECRET_FILE)

def service_config(name):
    cfg=load_settings()[name].copy()
    cfg.update(load_secrets().get(name,{}))
    mapping={'geoserver':{'url':'GEOSERVER_URL','username':'GEOSERVER_USERNAME','password':'GEOSERVER_PASSWORD'},
             'postgres':{'host':'PGHOST','port':'PGPORT','dbname':'PGDATABASE','user':'PGUSER','password':'PGPASSWORD'}}
    for key,environment in mapping[name].items():
        if environment in os.environ:
            cfg[key]=os.environ[environment]
    if name=='postgres':
        cfg['port']=int(cfg['port'])
    return cfg
