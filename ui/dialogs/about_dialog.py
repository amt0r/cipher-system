import customtkinter as ctk

from ui.base_dialog import BaseDialog


class AboutDialog(BaseDialog):
    def __init__(self, master):
        super().__init__(master, title="About Developer", geometry="400x260")
        self._build()

    def _build(self) -> None:
        ctk.CTkLabel(
            self,
            text="Cipher System",
            font=ctk.CTkFont(size=20, weight="bold"),
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            self,
            text="Caesar & Trithemius Encryption Tool",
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
