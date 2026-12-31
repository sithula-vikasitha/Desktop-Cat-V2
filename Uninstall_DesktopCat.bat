@echo off
setlocal
echo ==========================================
echo   Uninstalling Desktop Cat...
echo ==========================================

taskkill /f /im CatPet.exe >nul 2>nul

set "INSTALL_DIR=%LocalAppData%\Programs\DesktopCat"
if exist "%INSTALL_DIR%" rmdir /s /q "%INSTALL_DIR%"

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$desktop = [Environment]::GetFolderPath('Desktop'); ^
   $startMenu = [Environment]::GetFolderPath('Programs'); ^
   $startup = [Environment]::GetFolderPath('Startup'); ^
   foreach ($dir in @($desktop, $startMenu, $startup)) { ^
     $lnk = Join-Path $dir 'Desktop Cat.lnk'; ^
     if (Test-Path $lnk) { Remove-Item $lnk -Force }; ^
   }; ^
   $uninstall = Join-Path $startMenu 'Desktop Cat Uninstall.lnk'; ^
   if (Test-Path $uninstall) { Remove-Item $uninstall -Force }"

echo.
echo Desktop Cat uninstalled successfully!
pause