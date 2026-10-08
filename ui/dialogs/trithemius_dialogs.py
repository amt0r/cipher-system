from __future__ import annotations

from typing import Callable

import customtkinter as ctk

from core.trithemius import TrithemiusKey, TrithemiusKeyMode
from core.validators import TrithemiusKeyValidator
from ui.base_dialog import BaseDialog, BaseInputDialog
from ui.theme import Colors


class _CoefficientsKeyDialog(BaseInputDialog):
    _FORMULA: str
    _COEFFICIENTS: tuple[str, ...]
    _MODE: TrithemiusKeyMode

    def _build(self) -> None:
        ctk.CTkLabel(
            self,
            text=self._FORMULA,
            font=ctk.CTkFont(size=14, weight="bold"),
        ).pack(pady=(15, 10))

        frame = ctk.CTkFrame(self, fg_color="transparent")
        frame.pack(pady=5)

        self._entries: dict[str, ctk.CTkEntry] = {}
        for row, name in enumerate(self._COEFFICIENTS):
            ctk.CTkLabel(frame, text=f"{name}:", font=ctk.CTkFont(size=14)).grid(
                row=row, column=0, padx=5, pady=5,
            )
            entry = ctk.CTkEntry(frame, width=80, justify="center")
            entry.grid(row=row, column=1, padx=5, pady=5)
            self._entries[name.lower()] = entry

        self._add_error_label()
        first_entry = next(iter(self._entries.values()))
        self.after(150, first_entry.focus_set)

    def _on_submit(self) -> None:
        try:
            values = {
                name: TrithemiusKeyValidator.validate_int(entry.get(), name.upper())
                for name, entry in self._entries.items()
            }
            self._result = TrithemiusKey(self._MODE, **values)
            self.destroy()
        except ValueError as e:
            self._show_error(str(e))


class TrithemiusLinearKeyDialog(_CoefficientsKeyDialog):
    _FORMULA = "Linear: k = A * p + B"
    _COEFFICIENTS = ("A", "B")
    _MODE = TrithemiusKeyMode.LINEAR

    def __init__(self, master):
        super().__init__(master, title="Trithemius Linear Key", geometry="300x200")


class TrithemiusQuadraticKeyDialog(_CoefficientsKeyDialog):
    _FORMULA = "Quadratic: k = A * p² + B * p + C"
    _COEFFICIENTS = ("A", "B", "C")
    _MODE = TrithemiusKeyMode.QUADRATIC

    def __init__(self, master):
        super().__init__(master, title="Trithemius Quadratic Key", geometry="300x240")


class TrithemiusKeywordDialog(BaseInputDialog):
    def __init__(self, master):
        super().__init__(master, title="Trithemius Keyword", geometry="350x160")

    def _build(self) -> None:
        ctk.CTkLabel(
            self,
            text="Keyword (passphrase):",
            font=ctk.CTkFont(size=14, weight="bold"),
        ).pack(pady=(20, 10))

        self._entry = ctk.CTkEntry(
            self, width=250, justify="center", font=ctk.CTkFont(size=14)
        )
        self._entry.pack()
        self.after(150, self._entry.focus_set)
        self._add_error_label()

    def _on_submit(self) -> None:
        try:
            keyword = TrithemiusKeyValidator.validate_keyword(self._entry.get())
            self._result = TrithemiusKey(TrithemiusKeyMode.KEYWORD, keyword=keyword)
            self.destroy()
        except ValueError as e:
            self._show_error(str(e))


class KnownPlaintextAttackDialog(BaseDialog):
    def __init__(self, master, on_attack: Callable):
        super().__init__(
            master,
            title="Known-Plaintext Attack",
            geometry="620x520",
            resizable=True,
        )
        self._on_attack_cb = on_attack
        self._build()

    def _build(self) -> None:
        ctk.CTkLabel(self, text="Known Plaintext:", font=ctk.CTkFont(size=14)).pack(
            pady=(10, 5), padx=15, anchor="w"
        )
        self._plaintext = ctk.CTkTextbox(
            self, height=100, font=ctk.CTkFont(family="Consolas", size=13),
        )
        self._plaintext.pack(fill="x", padx=15)

        ctk.CTkLabel(self, text="Ciphertext:", font=ctk.CTkFont(size=14)).pack(
            pady=(10, 5), padx=15, anchor="w"
        )
        self._ciphertext = ctk.CTkTextbox(
            self, height=100, font=ctk.CTkFont(family="Consolas", size=13),
        )
        self._ciphertext.pack(fill="x", padx=15)

        ctk.CTkButton(self, text="Run Attack", command=self._on_attack).pack(pady=12)

        ctk.CTkLabel(self, text="Results:", font=ctk.CTkFont(size=14)).pack(
            pady=(5, 4), padx=15, anchor="w"
        )

        self._result_labels: dict[str, ctk.CTkLabel] = {}
        results_frame = ctk.CTkFrame(self, fg_color="transparent")
        results_frame.pack(fill="x", padx=15, pady=(0, 10))

        for name in ("Linear", "Quadratic", "Keyword"):
            row = ctk.CTkFrame(results_frame, fg_color="transparent")
            row.pack(fill="x", pady=2)
            ctk.CTkLabel(
                row,
                text=f"{name}:",
                font=ctk.CTkFont(size=13, weight="bold"),
                width=80,
                anchor="w",
            ).pack(side="left")
            lbl = ctk.CTkLabel(
                row,
                text="—",
                font=ctk.CTkFont(family="Consolas", size=13),
                anchor="w",
                wraplength=480,
                justify="left",
            )
            lbl.pack(side="left", fill="x", expand=True)
            self._result_labels[name.lower()] = lbl

    def _on_attack(self) -> None:
        plaintext = self._plaintext.get("0.0", "end").strip()
        ciphertext = self._ciphertext.get("0.0", "end").strip()

        for lbl in self._result_labels.values():
            lbl.configure(text="—", text_color=lbl.cget("text_color"))

        try:
            results = self._on_attack_cb(plaintext, ciphertext)
        except ValueError as e:
            for lbl in self._result_labels.values():
                lbl.configure(text=f"Error: {e}", text_color=Colors.ERROR)
            return

        if results.linear:
            k = results.linear
            self._set_result("linear", f"A={k.a}, B={k.b}  (k = {k.a}·p + {k.b})", success=True)
        else:
            self._set_result("linear", "Not found", success=False)

        if results.quadratic:
            k = results.quadratic
            self._set_result("quadratic", f"A={k.a}, B={k.b}, C={k.c}  (k = {k.a}·p² + {k.b}·p + {k.c})", success=True)
        else:
            self._set_result("quadratic", "Not found", success=False)

        if results.keyword:
            self._set_result("keyword", f'"{results.keyword.keyword}"', success=True)
        else:
            self._set_result("keyword", "Not found", success=False)

    def _set_result(self, name: str, text: str, *, success: bool) -> None:
        color = Colors.SUCCESS if success else Colors.ERROR
        self._result_labels[name].configure(text=text, text_color=color)

