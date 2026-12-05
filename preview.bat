@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PY=C:\Users\lchen\.workbuddy\binaries\python\envs\default\Scripts\python.exe
if not exist "%PY%" set PY=python
"%PY%" tools\preview.py
start "" "%~dp0preview\index.html"
