#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GUI for editing timeline.config.ini and running rescale_available.py actions."""

from __future__ import annotations

import subprocess
import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, scrolledtext, ttk
from typing import Any, Dict, List, Optional

from rescale_available import get_app_base_path, read_config, write_config


def _runner_argv(extra: List[str]) -> List[str]:
    base = get_app_base_path()
    if getattr(sys, "frozen", False):
        return [sys.executable] + extra
    return [sys.executable, str(base / "rescale_available.py")] + extra


class RescaleApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Long Game — timeline.config.ini")
        self.minsize(720, 560)

        self.base_path = get_app_base_path()
        self.config_path = self.base_path / "timeline.config.ini"

        self._build_form()
        self._build_actions()
        self._build_log()

        self._load_from_file()

    def _build_form(self) -> None:
        frame = ttk.LabelFrame(self, text="Настройки / Settings", padding=8)
        frame.pack(fill=tk.X, padx=8, pady=8)

        self.vars: Dict[str, tk.Variable] = {}
        rows = [
            ("GAME_PATH", "GAME_PATH", "path"),
            ("MODS_PATH", "MODS_PATH", "path"),
            ("OLD_START", "OLD_START", "int"),
            ("OLD_END", "OLD_END", "int"),
            ("NEW_START", "NEW_START", "int"),
            ("NEW_END", "NEW_END", "int"),
            ("RESEARCH_COST_KOF", "RESEARCH_COST_KOF", "float"),
            ("MIN_DURATION_YEARS", "MIN_DURATION_YEARS", "int"),
        ]

        for row, (key, label, kind) in enumerate(rows):
            ttk.Label(frame, text=label, width=20).grid(row=row, column=0, sticky=tk.W, pady=2)
            if kind == "path":
                var = tk.StringVar()
                entry = ttk.Entry(frame, textvariable=var, width=56)
                entry.grid(row=row, column=1, sticky=tk.EW, padx=4, pady=2)
                ttk.Button(
                    frame,
                    text="…",
                    width=3,
                    command=lambda k=key: self._browse_path(k),
                ).grid(row=row, column=2, pady=2)
            elif kind == "float":
                var = tk.StringVar()
                ttk.Entry(frame, textvariable=var, width=20).grid(
                    row=row, column=1, sticky=tk.W, padx=4, pady=2
                )
            else:
                var = tk.StringVar()
                ttk.Entry(frame, textvariable=var, width=20).grid(
                    row=row, column=1, sticky=tk.W, padx=4, pady=2
                )
            self.vars[key] = var

        self.vars["KEEP_FOREVER_END"] = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            frame,
            text="KEEP_FOREVER_END (сохранять конец 3000 / keep year 3000)",
            variable=self.vars["KEEP_FOREVER_END"],
        ).grid(row=len(rows), column=0, columnspan=3, sticky=tk.W, pady=6)

        frame.columnconfigure(1, weight=1)

        ttk.Button(frame, text="Сохранить в timeline.config.ini / Save", command=self._save_config).grid(
            row=len(rows) + 1, column=0, columnspan=3, sticky=tk.EW, pady=4
        )

    def _build_actions(self) -> None:
        bar = ttk.Frame(self, padding=(8, 0))
        bar.pack(fill=tk.X)

        ttk.Button(
            bar,
            text="1. Тестовый запуск (preview / --what-if)",
            command=lambda: self._run_action(["--what-if"], "TEST RUN"),
        ).pack(side=tk.LEFT, padx=4)
        ttk.Button(
            bar,
            text="2. Применить (apply)",
            command=lambda: self._run_action(["--apply"], "APPLY"),
        ).pack(side=tk.LEFT, padx=4)
        ttk.Button(
            bar,
            text="3. Отменить изменения (restore)",
            command=lambda: self._run_action(["--restore"], "RESTORE"),
        ).pack(side=tk.LEFT, padx=4)

    def _build_log(self) -> None:
        ttk.Label(self, text="Вывод скрипта / Script output", padding=(8, 4)).pack(anchor=tk.W)
        self.log = scrolledtext.ScrolledText(self, height=18, wrap=tk.WORD, font=("Consolas", 10))
        self.log.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))

    def _browse_path(self, key: str) -> None:
        path = filedialog.askdirectory(initialdir=self.vars[key].get() or str(self.base_path))
        if path:
            self.vars[key].set(path)

    def _load_from_file(self) -> None:
        try:
            cfg = read_config(self.config_path)
        except FileNotFoundError:
            messagebox.showwarning(
                "Config",
                f"Файл не найден / not found:\n{self.config_path}",
            )
            return
        self.vars["GAME_PATH"].set(cfg["GAME_PATH"])
        self.vars["MODS_PATH"].set(cfg["MODS_PATH"])
        self.vars["OLD_START"].set(str(cfg["OLD_START"]))
        self.vars["OLD_END"].set(str(cfg["OLD_END"]))
        self.vars["NEW_START"].set(str(cfg["NEW_START"]))
        self.vars["NEW_END"].set(str(cfg["NEW_END"]))
        self.vars["RESEARCH_COST_KOF"].set(str(cfg["RESEARCH_COST_KOF"]))
        self.vars["MIN_DURATION_YEARS"].set(str(cfg["MIN_DURATION_YEARS"]))
        self.vars["KEEP_FOREVER_END"].set(cfg["KEEP_FOREVER_END"])

    def _collect_config(self) -> Optional[Dict[str, Any]]:
        try:
            return {
                "GAME_PATH": self.vars["GAME_PATH"].get().strip(),
                "MODS_PATH": self.vars["MODS_PATH"].get().strip(),
                "OLD_START": int(self.vars["OLD_START"].get().strip()),
                "OLD_END": int(self.vars["OLD_END"].get().strip()),
                "NEW_START": int(self.vars["NEW_START"].get().strip()),
                "NEW_END": int(self.vars["NEW_END"].get().strip()),
                "RESEARCH_COST_KOF": float(self.vars["RESEARCH_COST_KOF"].get().strip()),
                "MIN_DURATION_YEARS": int(self.vars["MIN_DURATION_YEARS"].get().strip()),
                "KEEP_FOREVER_END": bool(self.vars["KEEP_FOREVER_END"].get()),
            }
        except ValueError as e:
            messagebox.showerror("Ошибка / Error", f"Неверное значение поля / invalid field:\n{e}")
            return None

    def _save_config(self) -> bool:
        cfg = self._collect_config()
        if cfg is None:
            return False
        if not cfg["GAME_PATH"] or not cfg["MODS_PATH"]:
            messagebox.showerror("Ошибка / Error", "Укажите GAME_PATH и MODS_PATH.")
            return False
        write_config(self.config_path, cfg)
        self._append_log(f"Saved {self.config_path}\n\n")
        return True

    def _append_log(self, text: str) -> None:
        self.log.insert(tk.END, text)
        self.log.see(tk.END)

    def _run_action(self, extra: List[str], title: str) -> None:
        if not self._save_config():
            return

        if title == "APPLY":
            if not messagebox.askyesno(
                "Apply",
                "Применить изменения к файлам игры?\n"
                "Будут созданы .bak-бэкапы.\n\n"
                "Apply changes to game files?\nBackups will be created.",
            ):
                return
        elif title == "RESTORE":
            if not messagebox.askyesno(
                "Restore",
                "Восстановить script.ini и research.ini из .bak?\n\n"
                "Restore from .bak backups?",
            ):
                return

        cmd = _runner_argv(["--config", str(self.config_path)] + extra)
        self._append_log(f"=== {title} ===\n")
        self._append_log(" ".join(cmd) + "\n\n")
        self.update_idletasks()

        try:
            result = subprocess.run(
                cmd,
                cwd=str(self.base_path),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
        except OSError as e:
            messagebox.showerror("Ошибка / Error", str(e))
            return

        if result.stdout:
            self._append_log(result.stdout)
        if result.stderr:
            self._append_log(result.stderr)
        self._append_log(f"\n[exit code {result.returncode}]\n\n")

        if result.returncode != 0:
            messagebox.showwarning(
                "Завершено с ошибкой / Finished with errors",
                f"Код возврата / exit code: {result.returncode}",
            )


def run_gui() -> None:
    app = RescaleApp()
    app.mainloop()
