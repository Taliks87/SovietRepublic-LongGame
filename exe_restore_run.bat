@echo off
chcp 65001 >nul
echo === RESTORE RUN (restore from backup) ===
rescale_available.exe --restore
pause
