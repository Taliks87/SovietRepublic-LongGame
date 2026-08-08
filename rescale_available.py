#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Пропорционально пересчитывает $AVAILABLE в script.ini файлов игры Soviet Republic.
Также обрабатывает research.ini: масштабирует $YEAR и умножает $COST на RESEARCH_COST_KOF
"""

import argparse
import os
import re
import sys
from pathlib import Path
from typing import List, Tuple, Optional, Dict, Any

FOREVER_YEAR = 3000

# Паттерны для поиска в файлах
AVAILABLE_PATTERN = re.compile(r'^\$AVAILABLE\s+(\d+)\s+(\d+)\s*$')
ORIGINAL_PATTERN = re.compile(r'^;\s*ORIGINAL_AVAILABLE\s+(\d+)\s+(\d+)\s*$')
YEAR_PATTERN = re.compile(r'^\$YEAR\s+(\d+)\s*$')
ORIGINAL_YEAR_PATTERN = re.compile(r'^;\s*ORIGINAL_YEAR\s+(\d+)\s*$')
COST_PATTERN = re.compile(r'^\$COST\s+(\d+)\s*$')
ORIGINAL_COST_PATTERN = re.compile(r'^;\s*ORIGINAL_COST\s+(\d+)\s*$')
MEDIA_FOLDER = "media_soviet"

def read_config(path: Path) -> Dict[str, Any]:
    defaults = {
        "GAME_PATH": "",
        "MODS_PATH": "",
        "OLD_START": 1900,
        "OLD_END": 2000,
        "NEW_START": 1800,
        "NEW_END": 2000,
        "KEEP_FOREVER_END": True,
        "MIN_DURATION_YEARS": 1,
        "RESEARCH_COST_KOF": 1.0
    }
    
    if not path.exists():
        raise FileNotFoundError(f"Config not found: {path}")

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(";"):
                continue
            if "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip()

            if key == "GAME_PATH":
                defaults["GAME_PATH"] = value
            elif key == "MODS_PATH":
                defaults["MODS_PATH"] = value
            elif key == "OLD_START":
                defaults["OLD_START"] = int(value)
            elif key == "OLD_END":
                defaults["OLD_END"] = int(value)
            elif key == "NEW_START":
                defaults["NEW_START"] = int(value)
            elif key == "NEW_END":
                defaults["NEW_END"] = int(value)
            elif key == "KEEP_FOREVER_END":
                val_lower = value.lower()
                defaults["KEEP_FOREVER_END"] = val_lower in ("1", "true", "yes", "on")
            elif key == "MIN_DURATION_YEARS":
                defaults["MIN_DURATION_YEARS"] = int(value)
            elif key == "RESEARCH_COST_KOF":  # Добавляем обработку нового параметра
                defaults["RESEARCH_COST_KOF"] = float(value)
                
    return defaults


def write_config(path: Path, config: Dict[str, Any]) -> None:
    keep = "true" if config["KEEP_FOREVER_END"] else "false"
    content = f"""; Path to the game root folder
GAME_PATH={config["GAME_PATH"]}
; Path to the mods folder
MODS_PATH={config["MODS_PATH"]}

; Original "reference" game range, which the $AVAILABLE values in script.ini are based on
OLD_START={config["OLD_START"]}
OLD_END={config["OLD_END"]}

; New game range — dates will be stretched/compressed proportionally
NEW_START={config["NEW_START"]}
NEW_END={config["NEW_END"]}

; Research cost multiplier
RESEARCH_COST_KOF={config["RESEARCH_COST_KOF"]}

; End year 3000 in the game means "available without a year limit"
; true = recalculate only the start, keep the end as 3000
; false = recalculate both start and end (3000 will become NEW_END)
KEEP_FOREVER_END={keep}

; Minimum duration of the availability window after recalculation (in years), 0 = no limit
MIN_DURATION_YEARS={config["MIN_DURATION_YEARS"]}
"""
    path.write_text(content, encoding="utf-8")


def get_app_base_path() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent


def convert_year(year: int, old_start: int, old_end: int, new_start: int, new_end: int) -> int:
    old_span = old_end - old_start
    if old_span == 0:
        return new_start

    new_span = new_end - new_start
    ratio = (year - old_start) / float(old_span)
    converted = int(round(new_start + ratio * new_span))

    if converted < new_start:
        converted = new_start
    if converted > new_end:
        converted = new_end

    return converted


def convert_range(start_year: int, end_year: int, settings: Dict[str, Any]) -> Tuple[int, int]:
    new_start = convert_year(
        start_year,
        settings["OLD_START"],
        settings["OLD_END"],
        settings["NEW_START"],
        settings["NEW_END"],
    )

    if end_year >= FOREVER_YEAR and settings["KEEP_FOREVER_END"]:
        new_end = FOREVER_YEAR
    else:
        new_end = convert_year(
            end_year,
            settings["OLD_START"],
            settings["OLD_END"],
            settings["NEW_START"],
            settings["NEW_END"],
        )

    min_duration = settings.get("MIN_DURATION_YEARS", 1)
    if min_duration > 0 and new_end != FOREVER_YEAR:
        min_end = new_start + min_duration
        if new_end < min_end:
            new_end = min(min_end, settings["NEW_END"])

    if new_end < new_start and new_end != FOREVER_YEAR:
        new_end = new_start

    return new_start, new_end


def update_script_ini(
    file_path: Path,
    settings: Dict[str, Any],
    preview: bool = False,
    skip_backup: bool = False,
) -> List[Dict[str, Any]]:
    lines = file_path.read_text(encoding="utf-8").splitlines()
    changes = []
    file_changed = False

    for i, line in enumerate(lines):
        # Пропускаем уже существующий ORIGINAL_AVAILABLE
        if ORIGINAL_PATTERN.match(line):
            continue

        m = AVAILABLE_PATTERN.match(line)
        if not m:
            continue

        current_start = int(m.group(1))
        current_end = int(m.group(2))

        # Определяем базовые значения: если строка выше — ORIGINAL_AVAILABLE, берём оттуда
        base_start, base_end = current_start, current_end
        if i > 0:
            prev_line = lines[i - 1]
            m_prev = ORIGINAL_PATTERN.match(prev_line)
            if m_prev:
                base_start = int(m_prev.group(1))
                base_end = int(m_prev.group(2))

        new_start, new_end = convert_range(base_start, base_end, settings)
        new_line = f"$AVAILABLE {new_start} {new_end}"

        if current_start == new_start and current_end == new_end:
            continue  # уже актуально

        changes.append({
            "file": str(file_path),
            "line": i + 1,
            "old_value": f"$AVAILABLE {current_start} {current_end}",
            "new_value": new_line,
        })

        # Вставляем комментарий ORIGINAL_AVAILABLE перед строкой $AVAILABLE, если его нет
        if i == 0 or not ORIGINAL_PATTERN.match(lines[i - 1]):
            original_comment = f"; ORIGINAL_AVAILABLE {base_start} {base_end}"
            lines.insert(i, original_comment)
            i += 1  # сдвигаем индекс после вставки

        lines[i] = new_line
        file_changed = True

    if not file_changed:
        return changes

    if preview:
        return changes

    # Бэкап
    if not skip_backup:
        backup_path = file_path.with_suffix(".ini.bak")
        if not backup_path.exists():
            try:
                backup_path.write_text(file_path.read_text(encoding="utf-8"), encoding="utf-8")
            except Exception as e:
                print(f"Warning: failed to create backup for {file_path}: {e}", file=sys.stderr)

    file_path.write_text("\n".join(lines), encoding="utf-8")
    return changes


def update_research_ini(
    file_path: Path,
    settings: Dict[str, Any],
    preview: bool = False,
    skip_backup: bool = False,
) -> List[Dict[str, Any]]:
    lines = file_path.read_text(encoding="utf-8").splitlines()
    changes = []
    file_changed = False

    i = 0
    while i < len(lines):
        line = lines[i]

        if ORIGINAL_YEAR_PATTERN.match(line) or ORIGINAL_COST_PATTERN.match(line):
            i += 1
            continue

        m_year = YEAR_PATTERN.match(line)
        if m_year:
            current_year = int(m_year.group(1))
            base_year = current_year
            if i > 0:
                m_prev = ORIGINAL_YEAR_PATTERN.match(lines[i - 1])
                if m_prev:
                    base_year = int(m_prev.group(1))

            new_year = convert_year(
                base_year,
                settings["OLD_START"],
                settings["OLD_END"],
                settings["NEW_START"],
                settings["NEW_END"],
            )

            if current_year != new_year:
                new_line = f"$YEAR {new_year}"
                changes.append({
                    "file": str(file_path),
                    "line": i + 1,
                    "old_value": f"$YEAR {current_year}",
                    "new_value": new_line,
                })

                if i == 0 or not ORIGINAL_YEAR_PATTERN.match(lines[i - 1]):
                    lines.insert(i, f"; ORIGINAL_YEAR {base_year}")
                    i += 1

                lines[i] = new_line
                file_changed = True

            i += 1
            continue

        m_cost = COST_PATTERN.match(line)
        if m_cost:
            current_cost = int(m_cost.group(1))
            base_cost = current_cost
            if i > 0:
                m_prev = ORIGINAL_COST_PATTERN.match(lines[i - 1])
                if m_prev:
                    base_cost = int(m_prev.group(1))

            new_cost = int(round(base_cost * settings["RESEARCH_COST_KOF"]))

            if current_cost != new_cost:
                new_line = f"$COST {new_cost}"
                changes.append({
                    "file": str(file_path),
                    "line": i + 1,
                    "old_value": f"$COST {current_cost}",
                    "new_value": new_line,
                })

                if i == 0 or not ORIGINAL_COST_PATTERN.match(lines[i - 1]):
                    lines.insert(i, f"; ORIGINAL_COST {base_cost}")
                    i += 1

                lines[i] = new_line
                file_changed = True

            i += 1
            continue

        i += 1

    if not file_changed:
        return changes

    if preview:
        return changes

    if not skip_backup:
        backup_path = file_path.with_suffix(".ini.bak")
        if not backup_path.exists():
            try:
                backup_path.write_text(file_path.read_text(encoding="utf-8"), encoding="utf-8")
            except Exception as e:
                print(f"Warning: failed to create backup for {file_path}: {e}", file=sys.stderr)

    file_path.write_text("\n".join(lines), encoding="utf-8")
    return changes


def main():
    parser = argparse.ArgumentParser(
        description="Rescale $AVAILABLE in Soviet Republic script.ini files and process research.ini."
    )
    parser.add_argument("--config", type=Path, default="timeline.config.ini", help="Path to timeline.config.ini")
    parser.add_argument("--game-path", type=Path, help="Override GAME_PATH from config")
    parser.add_argument("--mods-path", type=Path, help="Override MODS_PATH from config")
    parser.add_argument("--what-if", action="store_true", help="Preview only, do not modify files")
    parser.add_argument("--apply", action="store_true", help="Apply changes to game files (default CLI mode when not using GUI)")
    parser.add_argument("--no-backup", action="store_true", help="Do not create .bak backups")
    parser.add_argument("--restore", action="store_true", help="Restore files from .bak backups")
    args = parser.parse_args()

    script_dir = get_app_base_path()
    if args.config.is_absolute():
        config_path = args.config
    else:
        config_path = script_dir / args.config

    try:
        config = read_config(config_path)
    except FileNotFoundError as e:
        print(e, file=sys.stderr)
        sys.exit(1)

    if args.game_path:
        config["GAME_PATH"] = str(args.game_path)

    game_root_path = Path(config["GAME_PATH"])
    if not game_root_path.exists():
        print(f"Game path not found: {game_root_path}", file=sys.stderr)
        sys.exit(1)

    media_path = game_root_path / MEDIA_FOLDER
    if not media_path.exists():
        print(f"{MEDIA_FOLDER} path not found: {media_path}", file=sys.stderr)
        sys.exit(1)

    research_path = media_path / "research" / "research.ini"

    mods_path = Path(config["MODS_PATH"])
    if not mods_path.exists():
        print(f"Mods path not found: {mods_path}", file=sys.stderr)
        sys.exit(1)

    old_span = config["OLD_END"] - config["OLD_START"]
    new_span = config["NEW_END"] - config["NEW_START"]

    if old_span <= 0:
        print("ERROR: OLD_END must be greater than OLD_START.", file=sys.stderr)
        sys.exit(1)
    if new_span <= 0:
        print("ERROR: NEW_END must be greater than NEW_START.", file=sys.stderr)
        sys.exit(1)

    print()
    print("Soviet Republic - Rescale $AVAILABLE and research.ini")
    print(f"Game path : {game_root_path}")
    print(f"Media path: {media_path}")
    print(f"Mods path : {mods_path}")
    print(f"Old range : {config['OLD_START']} - {config['OLD_END']}  (span {old_span} years)")
    print(f"New range : {config['NEW_START']} - {config['NEW_END']}  (span {new_span} years)")
    print(f"Forever   : keep end={FOREVER_YEAR} when KEEP_FOREVER_END={config['KEEP_FOREVER_END']}")
    print(f"Research  : cost multiplier RESEARCH_COST_KOF={config['RESEARCH_COST_KOF']}")
    print(f"Mode      : {'PREVIEW (no files changed)' if args.what_if else 'APPLY'}")
    print()

    print(f"Scanning recursively for script.ini in: {media_path} ...")
    script_files = list(media_path.rglob("script.ini"))
    mods_files = list(mods_path.rglob("script.ini"))
    script_files.extend(mods_files)

    if not script_files and not research_path.exists():
        print(f"No script.ini files found in {media_path} or {mods_path}, and research.ini not found.")
        sys.exit(0)

    print(f"Found {len(script_files)} file(s). Processing...")
    print()

    if args.restore:
        print("Restoring files from backups...")
        restore_files = list(script_files)
        if research_path.exists():
            restore_files.append(research_path)

        for file in restore_files:
            backup_path = file.with_suffix(".ini.bak")
            if backup_path.exists():
                try:
                    content = backup_path.read_text(encoding="utf-8")
                    file.write_text(content, encoding="utf-8")
                    print(f"Restored {file}")
                except Exception as e:
                    print(f"Error restoring {file}: {e}", file=sys.stderr)
            else:
                print(f"Backup not found for {file}", file=sys.stderr)
        print("Restore complete.")
        sys.exit(0)

    all_changes = []
    changed_files = 0
    skipped_files = 0

    if research_path.exists():
        print(f"Processing research.ini: {research_path}")
        try:
            research_changes = update_research_ini(
                research_path,
                config,
                preview=args.what_if,
                skip_backup=args.no_backup,
            )
            if research_changes:
                changed_files += 1
                all_changes.extend(research_changes)
            else:
                print("No changes needed in research.ini")
        except Exception as e:
            print(f"Error processing {research_path}: {e}", file=sys.stderr)
    else:
        print(f"research.ini not found: {research_path}", file=sys.stderr)

    # Обработка script.ini файлов
    for file in script_files:
        try:
            changes = update_script_ini(
                file,
                config,
                preview=args.what_if,
                skip_backup=args.no_backup,
            )
            if changes:
                changed_files += 1
                all_changes.extend(changes)
            else:
                skipped_files += 1
        except Exception as e:
            print(f"Error processing file {file}: {e}", file=sys.stderr)

    if not all_changes:
        print("No changes were needed.")
        if skipped_files > 0:
            print(f"({skipped_files} script.ini files were checked and found already up-to-date)")
        sys.exit(0)

    print(f"Changes: {len(all_changes)} line(s) in {changed_files} file(s)")
    print()

    base_len = len(str(media_path))
    for ch in all_changes:
        rel = ch["file"][base_len:].lstrip("\\/")
        print(f"{rel}:{ch['line']}")
        print(f"  [OLD] {ch['old_value']}")
        print(f"  [NEW] {ch['new_value']}")

    print()
    if args.what_if:
        print("Preview only. Run with --apply to apply changes.")
    else:
        print("Done. Backups created where necessary.")
        print("Note: Steam updates may overwrite game files. Keep your backups.")

if __name__ == "__main__":
    if len(sys.argv) == 1:
        from rescale_ui import run_gui

        run_gui()
    else:
        main()
