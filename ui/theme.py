import customtkinter as ctk


class Colors:
    SUCCESS = "#2FA572"
    ERROR = "#FF6B6B"


def setup_theme() -> None:
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("green")
