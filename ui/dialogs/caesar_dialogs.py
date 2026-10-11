import customtkinter as ctk

from core.caesar import BruteForceResult
from core.validators import KeyValidator
from ui.base_dialog import BaseDialog, BaseInputDialog
from ui.inputs import AppEntry, AppTextArea


class KeyDialog(BaseInputDialog):
    def __init__(self, master, *, title: str, max_key: int):
        self._max_key = max_key
        super().__init__(master, title=title, geometry="250x150")

    def _build(self) -> None:
        ctk.CTkLabel(
            self,
            text=f"Enter cipher key (1-{self._max_key}):",
            font=ctk.CTkFont(size=14, weight="bold"),
        ).pack(pady=(20, 10))

        self._entry = AppEntry(self, width=100)
        self._entry.pack()
        self.after(150, self._entry.focus_set)
        self._add_error_label()

    def _on_submit(self) -> None:
        try:
            self._result = KeyValidator.validate_str(self._entry.get_clean(), self._max_key)
            self.destroy()
        except ValueError as e:
            self._show_error(str(e))


class BruteForceDialog(BaseDialog):
    def __init__(self, master, results: list[BruteForceResult]):
        super().__init__(
            master,
            title="Brute Force Attack Results",
            geometry="600x500",
            resizable=True,
        )
        self._build(results)

    def _build(self, results: list[BruteForceResult]) -> None:
        ctk.CTkLabel(
            self,
            text="All Possible Decryptions",
            font=ctk.CTkFont(size=16, weight="bold"),
        ).pack(pady=(15, 10))

        textbox = AppTextArea(self, font_size=13)
        textbox.pack(fill="both", expand=True, padx=15, pady=(0, 10))

        for r in results:
            textbox.append_text(f"Key {r.key}\t {r.decrypted_text}\n")

        textbox.set_editable(False)
