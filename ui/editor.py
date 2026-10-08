import customtkinter as ctk


class Editor(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self._build()

    def _build(self) -> None:
        self._textbox = ctk.CTkTextbox(
            self,
            wrap="word",
            font=ctk.CTkFont(family="Consolas", size=14),
        )

        self._textbox.pack(fill="both", expand=True, padx=4, pady=4)

        self._bind_shortcuts()

        self._status_bar = ctk.CTkLabel(
            self,
            text="Ready",
            anchor="w",
            font=ctk.CTkFont(size=12),
            height=24,
        )

        self._status_bar.pack(fill="x", padx=8, pady=(0, 4))

    def _bind_shortcuts(self) -> None:
        tb = self._textbox._textbox
        tb.bind("<Control-BackSpace>", lambda e: self._delete_word_before())

    def _delete_word_before(self) -> str:
        tb = self._textbox._textbox
        tb.delete("insert -1c wordstart", "insert")
        return "break"

    def get_text(self) -> str:
        return self._textbox.get("0.0", "end").strip()

    def set_text(self, text: str) -> None:
        self._textbox.delete("0.0", "end")
        self._textbox.insert("0.0", text)

    def clear(self) -> None:
        self._textbox.delete("0.0", "end")

    def set_status(self, text: str) -> None:
        self._status_bar.configure(text=text)

    def set_editable(self, enabled: bool) -> None:
        state = "normal" if enabled else "disabled"
        self._textbox.configure(state=state)
