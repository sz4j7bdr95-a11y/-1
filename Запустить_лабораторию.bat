@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 run_local.py
  goto :end
)
where python >nul 2>nul
if %errorlevel%==0 (
  python run_local.py
  goto :end
)
echo Python 3 не найден.
echo Установите Python с https://www.python.org/downloads/windows/
echo При установке включите опцию Add Python to PATH.
pause
:end
