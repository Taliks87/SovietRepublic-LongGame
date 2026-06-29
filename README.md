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

## How to Apply the Modification

1. Open the game's mods folder. By default, it's located at:  
   `C:\SteamLibrary\steamapps\workshop\content\784150`.
2. Find the mod by locating the `timeline.config.ini` file (you can use the folder search).
3. If needed, adjust the era stretching range. To do this, change the `NEW_END` parameter value in the `timeline.config.ini` file.  
   For example, it currently reads `NEW_END=2200`. If you're happy with tripling the era (from the 1900–2000 range to 1900–2200), you can skip this step.
4. In the `timeline.config.ini` file, specify:
   * `GAME_PATH` — the full path to the **game root folder** (e.g. `...\SovietRepublic`). The script automatically uses the `media_soviet` subfolder inside it;
   * `MODS_PATH` — the path to the mods folder;
   * `RESEARCH_COST_KOF` — multiplier for research `$COST` values (e.g. `3.0` triples the cost).
5. If you want to preview the changes the script will make, run the `exe_test_run.bat` file.
6. To apply the changes, run `exe_apply_run.bat`. If successful, you'll see a list of adjusted dates and costs.

> **Important!** If you've added new vehicles via other mods or updated the game, run `exe_apply_run.bat` again to account for the changes.  
> If you decide to change the era length or research cost multiplier, repeat the steps starting from step 3.

---

## How to Revert the Changes

To restore the original settings:

1. Make sure `GAME_PATH` and `MODS_PATH` are correctly specified in the `timeline.config.ini` file (see step 4 above).
2. Run the `exe_restore_run.bat` script. It restores `script.ini` and `research.ini` files from their `.bak` backups.

---

## Script Customization

The script is written in Python. If you're interested in exploring its structure or making your own edits, open the `rescale_available.py` file.

Key parameters in `timeline.config.ini`:

| Parameter | Description |
|---|---|
| `OLD_START`, `OLD_END` | Reference date range the original game values are based on |
| `NEW_START`, `NEW_END` | Target date range after stretching |
| `RESEARCH_COST_KOF` | Multiplier applied to every `$COST` in `research.ini` |
| `KEEP_FOREVER_END` | Keep end year 3000 ("forever") unchanged when rescaling |
| `MIN_DURATION_YEARS` | Minimum availability window after recalculation |

For convenient execution of the Python version of the script, separate batch files are provided:

* `py_apply_run.bat` — apply changes;
* `py_restore_run.bat` — revert changes;
* `py_test_run.bat` — preview changes.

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

## Как применить модификацию

1. Откройте папку с модами игры. По умолчанию она находится по пути:  
   `C:\SteamLibrary\steamapps\workshop\content\784150`.
2. Найдите мод, отыскав файл `timeline.config.ini` (можно воспользоваться поиском по папке).
3. При необходимости настройте диапазон растягивания эпохи. Для этого измените значение параметра `NEW_END` в файле `timeline.config.ini`.  
   Например, сейчас там стоит `NEW_END=2200`. Если вас устраивает увеличение эпохи в 3 раза (с диапазона 1900–2000 до 1900–2200), этот шаг можно пропустить.
4. В файле `timeline.config.ini` укажите:
   * `GAME_PATH` — полный путь к **корневой папке игры** (например, `...\SovietRepublic`). Скрипт сам использует подпапку `media_soviet`;
   * `MODS_PATH` — путь к папке с модами;
   * `RESEARCH_COST_KOF` — коэффициент для параметров `$COST` в исследованиях (например, `3.0` утроит стоимость).
5. Если хотите заранее увидеть, какие изменения внесёт скрипт, запустите файл `exe_test_run.bat`.
6. Чтобы применить изменения, запустите `exe_apply_run.bat`. При успешном выполнении вы увидите список скорректированных дат и стоимостей.

> **Важно!** Если вы добавили новую технику через другие модификации или обновили игру, снова запустите `exe_apply_run.bat`, чтобы учесть изменения.  
> Если решите поменять длительность эпохи или коэффициент стоимости исследований, повторите действия, начиная с пункта 3.

---

## Как отменить изменения

Чтобы вернуть исходные настройки:

1. Убедитесь, что в файле `timeline.config.ini` корректно указаны `GAME_PATH` и `MODS_PATH` (см. пункт 4 выше).
2. Запустите скрипт `exe_restore_run.bat`. Он восстанавливает файлы `script.ini` и `research.ini` из `.bak`-бэкапов.

---

## Доработка скрипта

Скрипт написан на Python. Если вам интересно изучить его устройство или внести свои правки, откройте файл `rescale_available.py`.

Основные параметры в `timeline.config.ini`:

| Параметр | Описание |
|---|---|
| `OLD_START`, `OLD_END` | Опорный диапазон дат, на котором основаны исходные значения игры |
| `NEW_START`, `NEW_END` | Целевой диапазон дат после растягивания |
| `RESEARCH_COST_KOF` | Коэффициент, на который умножается каждый `$COST` в `research.ini` |
| `KEEP_FOREVER_END` | Сохранять конечный год 3000 («навсегда») без пересчёта |
| `MIN_DURATION_YEARS` | Минимальная длительность окна доступности после пересчёта |

Для удобного запуска Python‑версии скрипта предусмотрены отдельные bat‑файлы:

* `py_apply_run.bat` — применить изменения;
* `py_restore_run.bat` — отменить изменения;
* `py_test_run.bat` — предварительный просмотр изменений.

![Logo](image.jpg)
