@echo off
rem Serve this folder locally (study site + results API), then open it.
rem Close this window (or press Ctrl+C) to stop the server.
cd /d "%~dp0"
start "" http://127.0.0.1:8000/index.html
python server.py
if errorlevel 1 pause
