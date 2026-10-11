from __future__ import annotations

import re
import tkinter as tk
from typing import Any

import customtkinter as ctk

from ui.theme import Fonts


class InputShortcutHandler:
    @classmethod
    def attach(cls, widget: ctk.CTkEntry | ctk.CTkTextbox) -> None:
        inner = getattr(widget, "_entry", None) or getattr(widget, "_textbox", None)
        if inner is None:
            return

        inner.bind("<Control-Key>", lambda e: cls._on_control_key(inner, e))
        inner.bind("<Control-BackSpace>", lambda e: cls._on_delete_word_before(inner))
        inner.bind("<Control-Delete>", lambda e: cls._on_delete_word_after(inner))

    @classmethod
    def _on_control_key(cls, inner: tk.Entry | tk.Text, event: tk.Event) -> str | None:
        code = event.keycode
        char = event.char

        if code == 65 or char == "\x01":  # Ctrl + A
            return cls._on_select_all(inner)
        elif code == 67 or char == "\x03":  # Ctrl + C
            inner.event_generate("<<Copy>>")
            return "break"
        elif code == 88 or char == "\x18":  # Ctrl + X
            inner.event_generate("<<Cut>>")
            return "break"
        elif code == 86 or char == "\x16":  # Ctrl + V
            inner.event_generate("<<Paste>>")
            return "break"
        
        return None

    @staticmethod
    def _on_select_all(inner: tk.Entry | tk.Text) -> str:
        if isinstance(inner, tk.Entry):
            inner.select_range(0, "end")
            inner.icursor("end")
        else:
            inner.tag_add("sel", "1.0", "end")
            inner.mark_set("insert", "end")
        return "break"

    @staticmethod
    def _on_delete_word_before(inner: tk.Entry | tk.Text) -> str:
        if isinstance(inner, tk.Entry):
            pos = inner.index("insert")
            if pos > 0:
                text = inner.get()[:pos]
                m = re.search(r"(\s*\w+|\s*[^\w\s]+|\s+)$", text)
                start = pos - len(m.group(0)) if m else 0
                inner.delete(start, pos)
        else:
            inner.delete("insert -1c wordstart", "insert")
        return "break"

    @staticmethod
    def _on_delete_word_after(inner: tk.Entry | tk.Text) -> str:
        if isinstance(inner, tk.Entry):
            pos = inner.index("insert")
            text = inner.get()[pos:]
            m = re.match(r"^(\w+\s*|[^\w\s]+\s*|\s+)", text)
            if m:
                inner.delete(pos, pos + len(m.group(0)))
        else:
            inner.delete("insert", "insert wordend")
        return "break"


class AppEntry(ctk.CTkEntry):
    def __init__(
        self,
        master,
        *,
        width: int = 120,
        justify: str = "center",
        font: ctk.CTkFont | tuple | None = None,
        **kwargs: Any,
    ):
        if font is None:
            font = ctk.CTkFont(size=14)
        super().__init__(
            master,
            width=width,
            justify=justify,
            font=font,
            **kwargs,
        )
        InputShortcutHandler.attach(self)

    def get_clean(self) -> str:
        return self.get().strip()

    def set_value(self, val: Any) -> None:
        self.delete(0, "end")
        self.insert(0, str(val))

    def clear(self) -> None:
        self.delete(0, "end")


class AppTextArea(ctk.CTkTextbox):
    def __init__(
        self,
        master,
        *,
        wrap: str = "word",
        font_size: int = Fonts.MONO[1],
        font_family: str = Fonts.MONO[0],
        font: ctk.CTkFont | tuple | None = None,
        **kwargs: Any,
    ):
        if font is None:
            font = ctk.CTkFont(family=font_family, size=font_size)
        super().__init__(
            master,
            wrap=wrap,
            font=font,
            **kwargs,
        )
        InputShortcutHandler.attach(self)

    def get_text(self) -> str:
        return self.get("0.0", "end").strip()

    def get_raw_text(self) -> str:
        return self.get("0.0", "end")

    def set_text(self, text: str) -> None:
        self.delete("0.0", "end")
        self.insert("0.0", text)

    def clear(self) -> None:
        self.delete("0.0", "end")

    def append_text(self, text: str) -> None:
        self.insert("end", text)

    def set_editable(self, enabled: bool) -> None:
        state = "normal" if enabled else "disabled"
        self.configure(state=state)
