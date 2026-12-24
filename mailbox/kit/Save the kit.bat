@echo off
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 goto usepy
where python >nul 2>nul
if not errorlevel 1 goto usepython
echo Python is not installed on this computer. Ask your AI to install Python 3.13 with you.
goto end
:usepy
py "2 Tools\kit.py" save "saved by hand by the owner"
goto end
:usepython
python "2 Tools\kit.py" save "saved by hand by the owner"
:end
echo.
pause
