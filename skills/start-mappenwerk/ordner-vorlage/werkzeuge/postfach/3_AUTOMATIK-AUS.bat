@echo off
chcp 65001 >nul
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Postfach-Bruecke.ps1" -Modus automatik-aus
echo.
pause
