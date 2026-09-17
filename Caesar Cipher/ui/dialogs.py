import customtkinter as ctk

from core.brute_force import BruteForceResult


class KeyDialog(ctk.CTkToplevel):
    def __init__(self, master, title: str = "Enter Key"):
        super().__init__(master)
        self.title(title)
        self.geometry("300x160")
        self.resizable(False, False)
        self.transient(master)
        self.grab_set()

        self._result: int | None = None
        self._build()
        self.wait_window()

    def _build(self) -> None:
        ctk.CTkLabel(
            self,
            text="Enter cipher key (1–32):",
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


    def _on_ok(self) -> None:
        try:
            self._result = int(self._entry.get().strip())
        except ValueError:
            self._result = None
        self.destroy()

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