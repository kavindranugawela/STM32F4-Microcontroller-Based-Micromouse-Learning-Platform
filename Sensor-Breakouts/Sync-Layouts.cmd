@echo off
setlocal
cd /d "%~dp0"
python sync_panel.py
if errorlevel 1 pause
