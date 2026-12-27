from pathlib import Path
import os,sys,shutil,json,time,subprocess,http.client,urllib.parse
here=Path(__file__).resolve().parent
out=here.parent
plugin=Path.home()/'.dsh/profiles/desktop/node_modules/dsh-pet'
electron=Path.home()/'.dsh/electron/electron.exe'
node=shutil.which('node') or 'D:/nodejs/node.exe'
def launch(source):
    home=Path(os.environ.get('LOCALAPPDATA',str(here)))/'StarPostDSHPet'/'instances'/'KamisatoAyaka-v1'
    data=home/'dsh-pet'
    state=data/'standalone-runtime.json'
    if state.exists():
        try:
            d=json.loads(state.read_text('utf8'))
            conn=http.client.HTTPConnection('127.0.0.1',int(d['port']),timeout=1)
            conn.request('GET','/health')
            if conn.getresponse().status==200:
                st,b=call(d,'/dsh-pet-7340/config')
                if st==200 and b'kamisatoayaka' in b:return d
        except Exception:pass
    if not plugin.is_dir() or not electron.is_file():raise RuntimeError('没有找到本机 dsh-pet 或 Electron，请在 DeepSeek Harness 里安装 dsh-pet。')
    if not data.exists(): shutil.copytree(source/'dsh-pet',data)
    for loc in (data/'pet').glob('*-config.json*'):
        d=json.loads(loc.read_text('utf-8-sig'))
        if d['pets'][0]['display'] in ('none','browser'):
            d['pets'][0]['display']='desktop'
            loc.write_text(json.dumps(d,ensure_ascii=False,indent=2),'utf8')
    env=dict(os.environ,DSH_HOME=str(home),DSH_PET_ELECTRON_PATH=str(electron))
    with (home/'startup.log').open('ab') as log:
        proc=subprocess.Popen([node,str(plugin/'lib/standalone.js'),'--port','38796'],cwd=home,env=env,stdin=subprocess.DEVNULL,stdout=log,stderr=log,creationflags=subprocess.CREATE_NO_WINDOW)
    for i in range(60):
        time.sleep(.15)
        if proc.poll() is not None:break
        if state.exists():
            d=json.loads(state.read_text('utf8'))
            if d['pid']==proc.pid:return d
    raise RuntimeError('启动失败，请查看 '+str(home/'startup.log'))
def call(d,path,method='GET'):
    c=http.client.HTTPConnection('127.0.0.1',int(d['port']),timeout=5)
    c.request(method,urllib.parse.quote(path,safe='/'),headers={'X-DSH-Pet-Token':d['token']})
    r=c.getresponse()
    return r.status,r.read()
if __name__=='__main__':
    from tkinter import Tk,messagebox
    try:
        launch(here)
    except Exception as err:
        Tk().withdraw()
        messagebox.showerror('神里绫华 · 桌宠',str(err))
