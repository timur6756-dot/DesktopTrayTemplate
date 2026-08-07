@echo off
setlocal

powershell.exe -ExecutionPolicy Bypass -Command ^
"Start-Process powershell.exe -ArgumentList '-NoExit -ExecutionPolicy Bypass -File ""%~dp0Start-Dev.ps1""'"

endlocal