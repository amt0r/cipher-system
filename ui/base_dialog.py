import customtkinter as ctk

from ui.theme import Colors


class BaseDialog(ctk.CTkToplevel):
    def __init__(self, master, *, title: str, geometry: str, resizable: bool = False):
        super().__init__(master)
        self._result = None
        self.title(title)
        self.geometry(geometry)
        self.resizable(resizable, resizable)
        self.transient(master)
        self.grab_set()
        self.bind("<Escape>", lambda e: self.destroy())
        self.bind("<Return>", lambda e: self.destroy())

    def _add_error_label(self) -> None:
        self._error_label = ctk.CTkLabel(
            self,
            text="",
            text_color=Colors.ERROR,
            font=ctk.CTkFont(size=12),
            height=20,
        )
        self._error_label.pack(pady=(4, 0))

    def _show_error(self, message: str) -> None:
        self._error_label.configure(text=message)

    @property
    def result(self):
        return self._result


class BaseInputDialog(BaseDialog):
    def __init__(self, master, *, title: str, geometry: str, resizable: bool = False):
        super().__init__(master, title=title, geometry=geometry, resizable=resizable)
        self._build()
        self.bind("<Return>", lambda e: self._on_submit())
        self.wait_window()

    def _build(self) -> None:
        raise NotImplementedError

    def _on_submit(self) -> None:
        raise NotImplementedError
