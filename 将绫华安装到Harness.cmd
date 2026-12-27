@echo off
setlocal
set "PYTHONUTF8=1"
set "PYEXE=D:\python\pythonw.exe"
if not exist "%PYEXE%" set "PYEXE=pythonw.exe"
start "" "%PYEXE%" "%~dp0Ayaka\install.py"
