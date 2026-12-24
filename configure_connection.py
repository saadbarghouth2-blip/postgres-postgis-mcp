"""Test and save a single service's credentials locally on Windows; passwords are masked."""
import json, threading
import tkinter as tk
from tkinter import ttk
from local_service_credentials import load_settings,load_secrets,save_secrets,SETTINGS

SERVICE='postgres'

def main():
    if SERVICE=='geoserver':
        fields=[('url','URL'),('username','Username'),('password','Password')]
    else:
        fields=[('host','Host'),('port','Port'),('dbname','Database'),('user','Username'),('password','Password')]
    settings=load_settings()[SERVICE]
    root=tk.Tk(); root.title(SERVICE+' MCP - Connection setup')
    frame=ttk.Frame(root,padding=20); frame.pack(fill='both',expand=True)
    values={}
    for row,(key,label) in enumerate(fields):
        ttk.Label(frame,text=label).grid(row=row,column=0,sticky='w',padx=6,pady=4)
        variable=tk.StringVar(value='' if key=='password' else str(settings.get(key,'')))
        values[key]=variable
        ttk.Entry(frame,textvariable=variable,show='*' if key=='password' else '',width=56).grid(row=row,column=1)
    status=tk.StringVar(value='Passwords are encrypted for the current Windows user.')
    ttk.Label(frame,textvariable=status,wraplength=460).grid(row=len(fields),columnspan=2,pady=12)
    def verify():
        cfg={key:variable.get() for key,variable in values.items()}
        button.config(state='disabled'); status.set('Checking connection...')
        def done(message):
            status.set(message); button.config(state='normal')
        def work():
            try:
                if not cfg.get('password'):
                    raise ValueError('A password is required.')
                if SERVICE=='geoserver':
                    import httpx
                    with httpx.Client(timeout=15,trust_env=False,follow_redirects=False,auth=(cfg['username'],cfg['password'])) as client:
                        client.get(cfg['url'].rstrip('/')+'/rest/about/version.json').raise_for_status()
                else:
                    import psycopg
                    cfg['port']=int(cfg['port'])
                    with psycopg.connect(**cfg,connect_timeout=8) as connection:
                        connection.read_only=True
                        connection.execute('SELECT current_database()').fetchone()
                secrets=load_secrets(); secrets[SERVICE]=cfg; save_secrets(secrets)
                all_settings=load_settings(); all_settings[SERVICE]={k:v for k,v in cfg.items() if k!='password'}
                SETTINGS.parent.mkdir(parents=True,exist_ok=True)
                SETTINGS.write_text(json.dumps(all_settings,indent=2),encoding='utf-8')
                message='Connection verified and saved locally.'
            except Exception as exc:
                message='Connection failed ('+type(exc).__name__+'). Check the service and credentials.'
            root.after(0,lambda:done(message))
        threading.Thread(target=work,daemon=True).start()
    button=ttk.Button(frame,text='Test connection and save',command=verify)
    button.grid(row=len(fields)+1,column=1,sticky='e')
    root.mainloop()

if __name__=='__main__':
    main()
