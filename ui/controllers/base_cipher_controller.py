from tkinter import messagebox
from typing import Callable, Any
from functools import wraps

from ui.app_state import AppState
from ui.editor import Editor


def safe_action(error_title: str = "Error", error_types: tuple = (Exception,)) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            try:
                return func(self, *args, **kwargs)
            except error_types as e:
                messagebox.showerror(error_title, str(e))
        return wrapper
    return decorator


safe_cipher_action = safe_action(error_title="Validation Error", error_types=(ValueError, TypeError))
safe_file_action = safe_action(error_title="File Error", error_types=(Exception,))


class BaseCipherController:
    def __init__(self, master, editor: Editor, state: AppState):
        self._master = master
        self._editor = editor
        self._state = state

    @safe_cipher_action
    def _run_text_cipher(
        self,
        encrypt: bool,
        key: Any,
        encrypt_func: Callable[[str, Any], str],
        decrypt_func: Callable[[str, Any], str],
        status_msg: str,
    ) -> None:
        if key is None:
            return
        
        text = self._editor.get_text()
        result = encrypt_func(text, key) if encrypt else decrypt_func(text, key)
        
        self._editor.set_text(result)
        self._editor.set_status(status_msg)

    @safe_cipher_action
    def _run_binary_cipher(
        self,
        encrypt: bool,
        key: Any,
        encrypt_func: Callable[[bytes, Any], bytes],
        decrypt_func: Callable[[bytes, Any], bytes],
        status_msg: str,
    ) -> None:
        if self._state.binary_data is None:
            messagebox.showwarning("Warning", "No binary file loaded")
            return
        if key is None:
            return

        result = (
            encrypt_func(self._state.binary_data, key)
            if encrypt
            else decrypt_func(self._state.binary_data, key)
        )
        
        self._state.binary_data = result
        self._editor.clear()
        self._editor.set_status(status_msg)
