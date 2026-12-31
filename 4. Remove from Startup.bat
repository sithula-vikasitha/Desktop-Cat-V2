@echo off
del "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\Desktop Cat.lnk" >nul 2>nul
echo.
echo  Done. The cat will no longer start with Windows.
timeout /t 4 >nul
