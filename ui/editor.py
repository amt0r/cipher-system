import customtkinter as ctk

from ui.inputs import AppTextArea


class Editor(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self._build()

    def _build(self) -> None:
        self._textbox = AppTextArea(
            self,
            font_size=14,
        )
        self._textbox.pack(fill="both", expand=True, padx=4, pady=4)

        self._status_bar = ctk.CTkLabel(
            self,
            text="Ready",
            anchor="w",
            font=ctk.CTkFont(size=12),
            height=24,
        )
        self._status_bar.pack(fill="x", padx=8, pady=(0, 4))

    def get_text(self) -> str:
        return self._textbox.get_text()

    def set_text(self, text: str) -> None:
        self._textbox.set_text(text)

    def clear(self) -> None:
        self._textbox.clear()

    def set_status(self, text: str) -> None:
        self._status_bar.configure(text=text)

    def set_editable(self, enabled: bool) -> None:
        self._textbox.set_editable(enabled)
