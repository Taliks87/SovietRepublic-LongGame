@echo off
chcp 65001 >nul
echo === APPLY RUN (files will be modified, backups created) ===
python rescale_available.py --apply
pause