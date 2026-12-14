@echo off
powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File "%~dp0Publish-Website.ps1" %*
set "publishExit=%errorlevel%"
if not "%publishExit%"=="0" echo Publish failed. See the error above.
pause
exit /b %publishExit%
