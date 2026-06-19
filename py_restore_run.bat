@echo off
chcp 65001 >nul
echo === RESTORE RUN (restore from backup) ===
python rescale_available.py --restore
pause
