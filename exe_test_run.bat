@echo off
chcp 65001 >nul
echo === TEST RUN (preview only, no files changed) ===
rescale_available.exe --what-if
pause
