@echo off
rem Serve this folder locally so the study site can load the .md files, then open it.
rem Close this window (or press Ctrl+C) to stop the server.
cd /d "%~dp0"
start "" http://127.0.0.1:8000/index.html
python -m http.server 8000 --bind 127.0.0.1
if errorlevel 1 pause
