======= EN =======

Long Game — Stretching the Game Eras

What It Is

Long Game is a script that changes the years when vehicles become available in the game.
By default, it stretches the timeframe by a factor of two. For example, equipment that was originally available from 1925 to 1950 will, after applying the script, become available from 1950 to 2000.
The script is suitable for those who want to explore each era for longer and experience the transitions between them more vividly. It will be especially useful for fans of Realistic Mode (“cosmonaut mode”) on high difficulty: in this mode, game time passes very quickly, and Long Game helps to address this.


How to Apply the Modification

1. Open the game’s mods folder. By default, it is located at:
C:\SteamLibrary\steamapps\workshop\content\784150.
2. Find the mod by locating the file timeline.config.ini (you can use the folder search).
3. If necessary, adjust the era stretching range. To do this, change the value of the NEW_END parameter in the timeline.config.ini file.
For example, currently it is set to NEW_END=2100. If you are satisfied with doubling the era (from the 1900–2000 range to 1900–2100), you can skip this step.
4. In the timeline.config.ini file, specify:
GAME_PATH — the full path to the game folder;
MODS_PATH — the path to the mods folder.
5. If you want to preview the changes the script will make, run the exe_test_run.bat file.
6. To apply the changes, run exe_apply_run.bat. If successful, you will see a list of adjusted vehicle release dates.

- Important! If you have added new equipment via other modifications or updated the game, run exe_apply_run.bat again to account for the changes.
- If you decide to change the era duration, repeat the steps starting from point 3.


How to Revert the Changes

To restore the original settings:
Make sure that GAME_PATH and MODS_PATH are correctly specified in the timeline.config.ini file (see point 4 above).
Run the exe_restore_run.bat script.


Script Customization

The script is written in Python. If you’re interested in exploring its structure or making your own edits, open the rescale_available.py file.
Separate batch files are provided for conveniently running the Python version of the script:
py_apply_run.bat — apply changes;
py_restore_run.bat — revert changes;
py_test_run.bat — preview changes.


======= RU =======

Long Game — растяжение игровых эпох

Что это такое

Long Game — это скрипт, который меняет годы появления транспорта в игре.
По умолчанию он растягивает временные рамки в два раза. Например, техника, которая в оригинале была доступна с 1925 по 1950 год, после применения скрипта станет доступна с 1950 по 2000 год.
Скрипт подойдёт тем, кто хочет дольше исследовать каждую эпоху и ярче прочувствовать переходы между ними. Особенно он будет полезен поклонникам режима Realistic Mode («режим космонавта») на высокой сложности: в нём игровое время летит очень быстро, а Long Game помогает это исправить.


Как применить модификацию

1. Откройте папку с модами игры. По умолчанию она находится по пути:
C:\SteamLibrary\steamapps\workshop\content\784150.
2. Найдите мод, отыскав файл timeline.config.ini (можно воспользоваться поиском по папке).
3. При необходимости настройте диапазон растягивания эпохи. Для этого измените значение параметра NEW_END в файле timeline.config.ini.
Например, сейчас там стоит NEW_END=2100. Если вас устраивает увеличение эпохи в 2 раза (с диапазона 1900–2000 до 1900–2100), этот шаг можно пропустить.
4. В файле timeline.config.ini укажите:
GAME_PATH — полный путь к папке с игрой;
MODS_PATH — путь к папке с модами.
5. Если хотите заранее увидеть, какие изменения внесёт скрипт, запустите файл exe_test_run.bat.
6. Чтобы применить изменения, запустите exe_apply_run.bat. При успешном выполнении вы увидите список скорректированных дат выпуска техники.

- Важно! Если вы добавили новую технику через другие модификации или обновили игру, снова запустите exe_apply_run.bat, чтобы учесть изменения.
- Если решите поменять длительность эпохи, повторите действия, начиная с пункта 3.


Как отменить изменения

Чтобы вернуть исходные настройки:
1. Убедитесь, что в файле timeline.config.ini корректно указаны GAME_PATH и MODS_PATH (см. пункт 4 выше).
2. Запустите скрипт exe_restore_run.bat.


Доработка скрипта

Скрипт написан на Python. Если вам интересно изучить его устройство или внести свои правки, откройте файл rescale_available.py.
Для удобного запуска Python‑версии скрипта предусмотрены отдельные bat‑файлы:
py_apply_run.bat — применить изменения;
py_restore_run.bat — отменить изменения;
py_test_run.bat — предварительный просмотр изменений.