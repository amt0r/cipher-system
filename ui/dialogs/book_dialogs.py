from __future__ import annotations

import customtkinter as ctk

from core.validators import BookCipherValidator
from ui.base_dialog import BaseInputDialog
from ui.inputs import AppEntry, AppTextArea


class BookPoemDialog(BaseInputDialog):
    def __init__(self, master, *, title: str = "Book Cipher — Poem Key"):
        super().__init__(master, title=title, geometry="500x400", resizable=True)

    def _build(self) -> None:
        ctk.CTkLabel(
            self,
            text="Poem / key text:",
            font=ctk.CTkFont(size=14, weight="bold"),
        ).pack(pady=(15, 5), padx=15, anchor="w")

        self._poem_box = AppTextArea(
            self,
            height=220,
            font_size=13,
        )
        self._poem_box.pack(fill="both", expand=True, padx=15)

        cols_frame = ctk.CTkFrame(self, fg_color="transparent")
        cols_frame.pack(pady=(10, 5), padx=15, anchor="w")

        ctk.CTkLabel(
            cols_frame,
            text="Grid columns:",
            font=ctk.CTkFont(size=14),
        ).pack(side="left", padx=(0, 8))

        self._cols_entry = AppEntry(cols_frame, width=60)
        self._cols_entry.insert(0, "10")
        self._cols_entry.pack(side="left")

        self._add_error_label()

        self.after(150, self._poem_box.focus_set)

    def _on_submit(self) -> None:
        try:
            poem = BookCipherValidator.validate_poem(
                self._poem_box.get_text()
            )
            cols = BookCipherValidator.validate_cols(self._cols_entry.get_clean())
            self._result = (poem, cols)
            self.destroy()
        except ValueError as e:
            self._show_error(str(e))
