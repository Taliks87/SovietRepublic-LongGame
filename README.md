---

## 🇬🇧 EN Version

---



# Long Game — Stretching Game Eras



## What It Is



**Long Game** is a script that proportionally stretches the in-game timeline. It adjusts:



* **Vehicle availability** — `$AVAILABLE` dates in `script.ini` files (game and mods);

* **Research unlock years** — `$YEAR` values in `media_soviet\research\research.ini`;

* **Research costs** — `$COST` values in `research.ini`, multiplied by the `RESEARCH_COST_KOF` coefficient.



By default, it stretches the timeframe by a factor of three (from the 1900–2000 reference range to 1900–2200). For example, vehicles originally available from 1925 to 1950 will become available from 1975 to 2100 after applying the script.



The script is ideal for players who want to explore each era in more depth and feel the transitions between them more vividly. It's especially useful for fans of **Realistic Mode** ("cosmonaut mode") on high difficulty: in this mode, game time passes very quickly, and Long Game helps counteract that.



Before modifying files, the script creates `.bak` backups where needed and adds comment lines with original values (`ORIGINAL_AVAILABLE`, `ORIGINAL_YEAR`, `ORIGINAL_COST`), so repeated runs stay idempotent and restore is straightforward.



---



## Using the settings window (recommended)



This is the main way to configure and run Long Game.



1. **Start the UI:**

   * **Python:** If you have python on your PC, run `py_ui_run.bat`, or execute `python rescale_available.py` with no command-line arguments;

   * **Or built executable:** run `rescale_available.exe` with no arguments (double-click the exe in the mod folder).

   Typical **Steam** paths (other installs — pick folders in the window): game **`C:\SteamLibrary\steamapps\common\SovietRepublic`**, mods **`C:\SteamLibrary\steamapps\workshop\content\784150`**.

2. In the window, set **GAME_PATH** (game root folder) and **MODS_PATH** (workshop folder for Soviet Republic). Use **…** to pick folders.

3. Adjust timeline settings as needed — especially **NEW_START** / **NEW_END** (target era range) and **RESEARCH_COST_KOF** (research cost multiplier).

4. Click **Save** to write settings to `timeline.config.ini` in the mod folder.

5. **Test run** — preview what will change; game files are not modified (same as `--what-if`).

6. **Apply** — write changes to `script.ini` and `research.ini`; backups are created when needed.

7. **Restore** — revert those files from `.bak` backups if you want the original dates and costs back.



Script output appears in the log area at the bottom of the window.



> **Important!** After adding vehicles via other mods or updating the game, run **Apply** again. If you change era length or `RESEARCH_COST_KOF`, adjust settings and apply again.



### Parameters in `timeline.config.ini`



| Parameter | Description |

|---|---|

| `GAME_PATH`, `MODS_PATH` | Paths to the game and workshop mods folders |

| `OLD_START`, `OLD_END` | Reference date range the original game values are based on |

| `NEW_START`, `NEW_END` | Target date range after stretching |

| `RESEARCH_COST_KOF` | Multiplier applied to every `$COST` in `research.ini` |

| `KEEP_FOREVER_END` | Keep end year 3000 ("forever") unchanged when rescaling |

| `MIN_DURATION_YEARS` | Minimum availability window after recalculation |



---



## Batch files (console, optional)



If you prefer a console window or automation, use these files from the mod folder. They use the same `timeline.config.ini` as the UI.



| File | Action |

|---|---|

| `py_ui_run.bat` | Open settings window (Python) |

| `py_test_run.bat` / `exe_test_run.bat` | Preview only, no file changes |

| `py_apply_run.bat` / `exe_apply_run.bat` | Apply changes to game files |

| `py_restore_run.bat` / `exe_restore_run.bat` | Restore from `.bak` backups |



The `exe_*.bat` files call the built `rescale_available.exe`; the `py_*.bat` files call Python. Edit `timeline.config.ini` manually before using console batch files, or save settings once from the UI.



---



## Script customization



The script is written in Python. To inspect or change behavior, open `rescale_available.py`.



![Logo](image.jpg)



---

## 🇷🇺 RU Version

---



# Long Game — растяжение игровых эпох



## Что это такое



**Long Game** — это скрипт, который пропорционально растягивает игровую временную шкалу. Он изменяет:



* **Даты появления транспорта** — параметры `$AVAILABLE` в файлах `script.ini` (игра и моды);

* **Годы открытия исследований** — параметры `$YEAR` в файле `media_soviet\research\research.ini`;

* **Стоимость исследований** — параметры `$COST` в `research.ini`, умноженные на коэффициент `RESEARCH_COST_KOF`.



По умолчанию он растягивает временные рамки в три раза (с опорного диапазона 1900–2000 до 1900–2200). Например, техника, которая в оригинале была доступна с 1925 по 1950 год, после применения скрипта станет доступна с 1975 по 2100 год.



Скрипт подойдёт тем, кто хочет дольше исследовать каждую эпоху и ярче прочувствовать переходы между ними. Особенно он будет полезен поклонникам режима **Realistic Mode** («режим космонавта») на высокой сложности: в нём игровое время летит очень быстро, а Long Game помогает это исправить.



Перед изменением файлов скрипт при необходимости создаёт `.bak`-бэкапы и добавляет комментарии с исходными значениями (`ORIGINAL_AVAILABLE`, `ORIGINAL_YEAR`, `ORIGINAL_COST`), поэтому повторный запуск не накапливает изменения, а откат остаётся простым.



---



## Работа через окно настроек (рекомендуется)



Это основной способ настройки и запуска Long Game.



1. **Запустите UI:**

   * **Python:** Если у вас установлени Python на компьюторе, то запустите файл `py_ui_run.bat` или `python rescale_available.py` без параметров командной строки;

   * **Или собранный exe:** `rescale_available.exe` без аргументов (двойной щелчок по exe в папке мода).

   Типичные пути **Steam** (если установка в другом месте — укажите папки в окне): игра **`C:\SteamLibrary\steamapps\common\SovietRepublic`**, моды **`C:\SteamLibrary\steamapps\workshop\content\784150`**.

2. В окне укажите **GAME_PATH** (корень игры) и **MODS_PATH** (папка workshop для Soviet Republic). Кнопка **…** открывает выбор папки.

3. Настройте параметры временной шкалы — в первую очередь **NEW_START** / **NEW_END** и **RESEARCH_COST_KOF**.

4. Нажмите **Сохранить**, чтобы записать настройки в `timeline.config.ini` в папке мода.

5. **Тестовый запуск** — показать, что изменится; файлы игры не трогаются (аналог `--what-if`).

6. **Применить** — внести изменения в `script.ini` и `research.ini`; при необходимости создаются бэкапы.

7. **Отменить изменения** — вернуть файлы из `.bak`-бэкапов.



Вывод скрипта отображается в области лога внизу окна.



> **Важно!** После добавления техники другими модами или обновления игры снова нажмите **Применить**. При смене длительности эпохи или `RESEARCH_COST_KOF` измените настройки и примените снова.



### Параметры в `timeline.config.ini`



| Параметр | Описание |

|---|---|

| `GAME_PATH`, `MODS_PATH` | Пути к игре и папке модов workshop |

| `OLD_START`, `OLD_END` | Опорный диапазон дат исходной игры |

| `NEW_START`, `NEW_END` | Целевой диапазон после растягивания |

| `RESEARCH_COST_KOF` | Множитель для каждого `$COST` в `research.ini` |

| `KEEP_FOREVER_END` | Сохранять конечный год 3000 («навсегда») без пересчёта |

| `MIN_DURATION_YEARS` | Минимальная длительность окна доступности после пересчёта |



---



## Bat-файлы (консоль, по желанию)



Если удобнее консоль или автоматизация — используйте файлы из папки мода. Они читают тот же `timeline.config.ini`, что и UI.



| Файл | Действие |

|---|---|

| `py_ui_run.bat` | Открыть окно настроек (Python) |

| `py_test_run.bat` / `exe_test_run.bat` | Только просмотр, без изменения файлов |

| `py_apply_run.bat` / `exe_apply_run.bat` | Применить изменения к файлам игры |

| `py_restore_run.bat` / `exe_restore_run.bat` | Восстановление из `.bak`-бэкапов |



Файлы `exe_*.bat` вызывают собранный `rescale_available.exe`, `py_*.bat` — Python. Перед консольным запуском можно править `timeline.config.ini` вручную или один раз сохранить настройки из UI.



---



## Доработка скрипта



Скрипт написан на Python. Чтобы изучить логику или внести правки, откройте `rescale_available.py`.



![Logo](image.jpg)


