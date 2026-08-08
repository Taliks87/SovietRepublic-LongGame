@echo off
chcp 65001 >nul
echo === APPLY RUN (files will be modified, backups created) ===
rescale_available.exe --apply
pause