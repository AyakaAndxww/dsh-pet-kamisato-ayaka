from pathlib import Path
from tkinter import Tk,messagebox
import shutil
Tk().withdraw()
src=Path(__file__).resolve().parent/'dsh-pet'/'pet'
dst=Path.home()/'.dsh'/'dsh-pet'/'pet'
try:
    if not (Path.home()/'.dsh/profiles/desktop/node_modules/dsh-pet').is_dir():raise RuntimeError('请先安装 DeepSeek Harness 的 dsh-pet 插件。')
    files=[src/('kamisatoayaka'+tail) for tail in ['-animation','-character.png','-config.json']]
    if any((dst/f.name).exists() for f in files) or (dst/'kamisatoayaka-config.jsonc').exists():raise RuntimeError('角色已经存在，为保护已有设置，本次未覆盖文件。')
    if len(list(files[0].glob('*.webm')))!=24 or not all(f.exists() for f in files):raise RuntimeError('角色包不完整，请解压全部文件。')
    if messagebox.askokcancel('安装神里绫华','将新增神里绫华到本机 dsh-pet 角色目录。\n请先退出独立桌宠，安装后重启 DeepSeek Harness。\n\n'+str(dst)):
        dst.mkdir(exist_ok=True,parents=True)
        for f in files:
            if f.is_dir():shutil.copytree(f,dst/f.name)
            else:
                with f.open('rb') as r,(dst/f.name).open('xb') as w:shutil.copyfileobj(r,w)
        messagebox.showinfo('神里绫华','已安装。请重新启动 DeepSeek Harness 并启用 dsh-pet。')
except Exception as e:messagebox.showerror('安装提示',str(e))
