import customtkinter as ctk


class Colors:
    SUCCESS = "#2FA572"
    ERROR = "#FF6B6B"


class Fonts:
    MONO = ("Consolas", 13)
    MONO_LARGE = ("Consolas", 14)
    UI = ("Segoe UI", 13)


def setup_theme() -> None:
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("green")
