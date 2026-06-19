@echo off
chcp 65001 >nul
echo === TEST RUN (preview only, no files changed) ===
python rescale_available.py --what-if
pause
