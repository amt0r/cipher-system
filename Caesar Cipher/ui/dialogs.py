import customtkinter as ctk

from core.brute_force import BruteForceResult
from core.validators import KeyValidator

class KeyDialog(ctk.CTkToplevel):
    def __init__(self, master, title: str, max_key: int):
        super().__init__(master)
        self._max_key = max_key
        self.title(title)
        self.geometry("250x150")
        self.resizable(False, False)
        self.transient(master)
        self.grab_set()

        self._result: int | None = None
        self._build()
        self.bind("<Escape>", lambda event: self.destroy())
        self.wait_window()


    def _build(self) -> None:
        ctk.CTkLabel(
            self,
            text=f"Enter cipher key (1-{self._max_key}):",
            font=ctk.CTkFont(size=14),
        ).pack(pady=(20, 10))

        self._entry = ctk.CTkEntry(
            self,
            width=100,
            justify="center",
            font=ctk.CTkFont(size=14),
        )
        self._entry.pack()
        self.after(150, self._entry.focus_set)
        self._entry.bind("<Return>", lambda _: self._on_ok())
        self._entry.bind("<Escape>", lambda event: self.destroy())

        self._error_label = ctk.CTkLabel(
            self,
            text="",
            text_color="#FF6B6B",
            font=ctk.CTkFont(size=12),
            height=20,
        )
        self._error_label.pack(pady=(4, 0))

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=8)


    def _on_ok(self) -> None:
        try:
            self._result = KeyValidator.validate_str(self._entry.get(), self._max_key)
            self.destroy()
        except ValueError as e:
            self._error_label.configure(text=str(e))

    @property
    def result(self) -> int | None:
        return self._result


class AboutDialog(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("About Developer")
        self.geometry("400x260")
        self.resizable(False, False)
        self.transient(master)
        self.grab_set()

        self._build()

        self.bind("<Escape>", lambda event: self.destroy())
        self.bind("<Return>", lambda event: self.destroy())

    def _build(self) -> None:
        ctk.CTkLabel(
            self,
            text="Caesar Cipher System",
            font=ctk.CTkFont(size=20, weight="bold"),
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            self,
            text="Symmetric Encryption Tool",
            font=ctk.CTkFont(size=14),
        ).pack(pady=5)

        ctk.CTkLabel(
            self,
            text="Developer: TB-31 Felchyn Mykola",
            font=ctk.CTkFont(size=14),
        ).pack(pady=5)

        ctk.CTkLabel(
            self,
            text="KPI | Software Security",
            font=ctk.CTkFont(size=14),
        ).pack(pady=5)


class BruteForceDialog(ctk.CTkToplevel):
    def __init__(self, master, results: list[BruteForceResult]):
        super().__init__(master)
        self.title("Brute Force Attack Results")
        self.geometry("600x500")
        self.transient(master)
        self.grab_set()

        self._build(results)

        self.bind("<Escape>", lambda event: self.destroy())
        self.bind("<Return>", lambda event: self.destroy())

    def _build(self, results: list[BruteForceResult]) -> None:
        ctk.CTkLabel(
            self,
            text="All Possible Decryptions",
            font=ctk.CTkFont(size=16, weight="bold"),
        ).pack(pady=(15, 10))

        textbox = ctk.CTkTextbox(
            self,
            wrap="word",
            font=ctk.CTkFont(family="Consolas", size=13),
        )
        textbox.pack(fill="both", expand=True, padx=15, pady=(0, 10))

        for r in results:
            textbox.insert("end", f"Key {r.key}\t {r.decrypted_text}\n")

        textbox.configure(state="disabled")