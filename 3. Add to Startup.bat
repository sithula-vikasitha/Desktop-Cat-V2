@echo off
setlocal
set "DIR=%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Startup')+'\Desktop Cat.lnk'); $s.TargetPath='%DIR%1. Start Cat.bat'; $s.WorkingDirectory='%DIR%'; $s.WindowStyle=7; $s.Save()"
echo.
echo  Done! The cat will now appear automatically every time Windows starts.
echo  (If you move this folder, run this file again.)
timeout /t 4 >nul
