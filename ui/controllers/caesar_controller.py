from tkinter import messagebox

from core.alphabets import MAX_BINARY_KEY, MAX_KEY
from services.caesar_service import CaesarService
from ui.app_state import AppState
from ui.controllers.base_cipher_controller import BaseCipherController
from ui.dialogs import BruteForceDialog, KeyDialog
from ui.editor import Editor


class CaesarController(BaseCipherController):
    def __init__(self, master, editor: Editor, state: AppState, service: CaesarService):
        super().__init__(master, editor, state)
        self._service = service

    def on_encrypt(self) -> None:
        self._process(encrypt=True)

    def on_decrypt(self) -> None:
        self._process(encrypt=False)

    def _process(self, encrypt: bool) -> None:
        is_binary = self._state.binary_data is not None
        op = "Encrypted" if encrypt else "Decrypted"
        
        if is_binary:
            key = self._ask_key(f"Caesar {'Encrypt' if encrypt else 'Decrypt'} Binary", MAX_BINARY_KEY)
            self._run_binary_cipher(
                encrypt=encrypt,
                key=key,
                encrypt_func=self._service.encrypt_binary,
                decrypt_func=self._service.decrypt_binary,
                status_msg=f"Caesar: Binary {op.lower()} with key {key}",
            )
        else:
            key = self._ask_key(f"Caesar {'Encrypt' if encrypt else 'Decrypt'}", MAX_KEY)
            self._run_text_cipher(
                encrypt=encrypt,
                key=key,
                encrypt_func=self._service.encrypt_text,
                decrypt_func=self._service.decrypt_text,
                status_msg=f"Caesar: {op} with key {key}",
            )

    def on_brute_force(self) -> None:
        try:
            results = self._service.brute_force_attack(self._editor.get_text())
            BruteForceDialog(self._master, results)
        except ValueError as e:
            messagebox.showerror("Validation Error", str(e))

    def _ask_key(self, title: str, max_key: int) -> int | None:
        dialog = KeyDialog(
            self._master,
            title=title,
            max_key=max_key,
        )
        return dialog.result
