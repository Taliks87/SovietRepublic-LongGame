======= EN =======



Long Game — Stretching the Game Eras



What It Is



Long Game is a script that proportionally stretches the in-game timeline. It adjusts:

- Vehicle availability — $AVAILABLE dates in script.ini files (game and mods);

- Research unlock years — $YEAR values in media_soviet\research\research.ini;

- Research costs — $COST values in research.ini, multiplied by the RESEARCH_COST_KOF coefficient.



By default, it stretches the timeframe by a factor of three (from the 1900–2000 reference range to 1900–2200). For example, equipment that was originally available from 1925 to 1950 will, after applying the script, become available from 1975 to 2100.

The script is suitable for those who want to explore each era for longer and experience the transitions between them more vividly. It will be especially useful for fans of Realistic Mode ("cosmonaut mode") on high difficulty: in this mode, game time passes very quickly, and Long Game helps to address this.



Before modifying files, the script creates .bak backups where needed and adds comment lines with original values (ORIGINAL_AVAILABLE, ORIGINAL_YEAR, ORIGINAL_COST), so repeated runs stay idempotent and restore is straightforward.





Using the settings window (recommended)



This is the main way to configure and run Long Game.



1. Start the UI:

   - Python: If you have python on your PC, run py_ui_run.bat, or python rescale_available.py with no command-line arguments;

   - Or built executable: run rescale_available.exe with no arguments.

   Typical Steam paths (other installs — pick folders in the window): game C:\SteamLibrary\steamapps\common\SovietRepublic, mods C:\SteamLibrary\steamapps\workshop\content\784150.

2. Set GAME_PATH (game root folder) and MODS_PATH (workshop folder for Soviet Republic). Use the "…" button to browse.

3. Adjust timeline settings — especially NEW_START / NEW_END and RESEARCH_COST_KOF.

4. Click Save to write settings to timeline.config.ini.

5. Test run — preview changes without modifying game files.

6. Apply — update script.ini and research.ini; backups are created when needed.

7. Restore — revert from .bak backups.



Script output appears in the log area at the bottom of the window.



- Important! After new mods or game updates, run Apply again. If you change era length or RESEARCH_COST_KOF, save and apply again.



Key parameters in timeline.config.ini:

GAME_PATH, MODS_PATH — paths to game and mods;

OLD_START, OLD_END — reference date range the original game values are based on;

NEW_START, NEW_END — target date range after stretching;

RESEARCH_COST_KOF — multiplier for every $COST in research.ini;

KEEP_FOREVER_END — keep end year 3000 ("forever") unchanged when rescaling;

MIN_DURATION_YEARS — minimum availability window after recalculation.





Batch files (console, optional)



Same timeline.config.ini as the UI. From the mod folder:



py_ui_run.bat — open settings window (Python);

py_test_run.bat / exe_test_run.bat — preview only;

py_apply_run.bat / exe_apply_run.bat — apply changes;

py_restore_run.bat / exe_restore_run.bat — restore from .bak backups.



exe_*.bat use rescale_available.exe; py_*.bat use Python. You can edit timeline.config.ini by hand or save once from the UI before using console batch files.





Script customization



The script is written in Python. To inspect or change behavior, open rescale_available.py.





======= RU =======



Long Game — растяжение игровых эпох



Что это такое



Long Game — это скрипт, который пропорционально растягивает игровую временную шкалу. Он изменяет:

- Даты появления транспорта — параметры $AVAILABLE в файлах script.ini (игра и моды);

- Годы открытия исследований — параметры $YEAR в файле media_soviet\research\research.ini;

- Стоимость исследований — параметры $COST в research.ini, умноженные на коэффициент RESEARCH_COST_KOF.



По умолчанию он растягивает временные рамки в три раза (с опорного диапазона 1900–2000 до 1900–2200). Например, техника, которая в оригинале была доступна с 1925 по 1950 год, после применения скрипта станет доступна с 1975 по 2100 год.

Скрипт подойдёт тем, кто хочет дольше исследовать каждую эпоху и ярче прочувствовать переходы между ними. Особенно он будет полезен поклонникам режима Realistic Mode («режим космонавта») на высокой сложности: в нём игровое время летит очень быстро, а Long Game помогает это исправить.



Перед изменением файлов скрипт при необходимости создаёт .bak-бэкапы и добавляет комментарии с исходными значениями (ORIGINAL_AVAILABLE, ORIGINAL_YEAR, ORIGINAL_COST), поэтому повторный запуск не накапливает изменения, а откат остаётся простым.





Работа через окно настроек (рекомендуется)



Это основной способ настройки и запуска Long Game.



1. Запустите UI:

   - Python: Если у вас установлени Python на компьюторе, запустите py_ui_run.bat или python rescale_available.py без параметров;

   - Или собранный exe: rescale_available.exe без аргументов.

   Типичные пути Steam (если установка в другом месте — укажите папки в окне): игра C:\SteamLibrary\steamapps\common\SovietRepublic, моды C:\SteamLibrary\steamapps\workshop\content\784150.

2. Укажите GAME_PATH (корень игры) и MODS_PATH (папка workshop для Soviet Republic). Кнопка «…» — выбор папки.

3. Настройте параметры — в первую очередь NEW_START / NEW_END и RESEARCH_COST_KOF.

4. Нажмите «Сохранить» — настройки запишутся в timeline.config.ini.

5. «Тестовый запуск» — просмотр без изменения файлов игры.

6. «Применить» — изменение script.ini и research.ini, при необходимости с бэкапами.

7. «Отменить изменения» — восстановление из .bak.



Вывод скрипта — в области лога внизу окна.



- Важно! После новых модов или обновления игры снова нажмите «Применить». При смене эпохи или RESEARCH_COST_KOF сохраните настройки и примените снова.



Основные параметры в timeline.config.ini:

GAME_PATH, MODS_PATH — пути к игре и модам;

OLD_START, OLD_END — опорный диапазон дат исходной игры;

NEW_START, NEW_END — целевой диапазон после растягивания;

RESEARCH_COST_KOF — множитель для каждого $COST в research.ini;

KEEP_FOREVER_END — сохранять год 3000 («навсегда») без пересчёта;

MIN_DURATION_YEARS — минимальная длительность окна доступности после пересчёта.





Bat-файлы (консоль, по желанию)



Тот же timeline.config.ini, что и у UI. Из папки мода:



py_ui_run.bat — окно настроек (Python);

py_test_run.bat / exe_test_run.bat — только просмотр;

py_apply_run.bat / exe_apply_run.bat — применить изменения;

py_restore_run.bat / exe_restore_run.bat — восстановление из .bak.



exe_*.bat вызывают rescale_available.exe, py_*.bat — Python. Можно править timeline.config.ini вручную или один раз сохранить настройки из UI.





Доработка скрипта



Скрипт написан на Python. Логика и правки — в файле rescale_available.py.


