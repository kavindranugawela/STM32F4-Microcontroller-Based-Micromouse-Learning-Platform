@echo off
setlocal
"%ProgramFiles%\KiCad\10.0\bin\python.exe" -u "%~dp0sync_and_export.py"
if errorlevel 1 (
    echo Update failed. Check the report folder shown above.
    if "%~1"=="" pause
    exit /b 1
)
if "%~1"=="" pause
exit /b 0
