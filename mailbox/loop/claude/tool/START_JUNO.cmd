@echo off
rem Double-click to start. No admin rights needed; nothing is installed system-wide.
setlocal
cd /d "%~dp0"
set "PY=%~dp0..\03_WORK\JUNO_NATIVE_RUNTIME_26DEC\_runtime\uv_launcher\Scripts\python.exe"
if exist "%PY%" "%PY%" -c "import sys;sys.exit(sys.version_info<(3,11))" >nul 2>&1 && goto run
for /d %%D in ("%~dp0..\03_WORK\JUNO_NATIVE_RUNTIME_26DEC\_runtime\python\cpython-3.13*") do set "PY=%%D\python.exe"
"%PY%" -c "import sys;sys.exit(sys.version_info<(3,11))" >nul 2>&1 && goto run
for /d %%D in ("%APPDATA%\uv\python\cpython-3.13*" "%LOCALAPPDATA%\Programs\Python\Python31*") do set "PY=%%D\python.exe"
"%PY%" -c "import sys;sys.exit(sys.version_info<(3,11))" >nul 2>&1 && goto run
set "PY=python"
"%PY%" -c "import sys;sys.exit(sys.version_info<(3,11))" >nul 2>&1 && goto run
echo No Python 3.11 or newer was found. Nothing was changed.
pause
exit /b 1
:run
"%PY%" "%~dp0JUNO_V8.py" %*
if errorlevel 1 echo It stopped with a problem. The lines above say why; starting it again resumes.
pause
