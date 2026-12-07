@echo off
setlocal
cd /d "%~dp0"
py -3 --version >nul 2>nul
if errorlevel 1 goto python
py -3 assistent.py
goto done
:python
python --version >nul 2>nul
if errorlevel 1 goto missing
python assistent.py
goto done
:missing
echo Installera Python 3 for Windows och starta sedan igen.
pause
exit /b 1
:done
if errorlevel 1 pause
