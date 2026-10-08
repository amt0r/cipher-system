from tkinter import messagebox

from core.trithemius import TrithemiusKeyMode
from services.trithemius_service import TrithemiusService
from ui.app_state import AppState
from ui.controllers.base_cipher_controller import BaseCipherController
from ui.dialogs import (
    KnownPlaintextAttackDialog,
    TrithemiusKeywordDialog,
    TrithemiusLinearKeyDialog,
    TrithemiusQuadraticKeyDialog,
)
from ui.editor import Editor


class TrithemiusController(BaseCipherController):
    def __init__(self, master, editor: Editor, state: AppState, service: TrithemiusService):
        super().__init__(master, editor, state)
        self._service = service

    def on_encrypt_linear(self) -> None:
        self._process(TrithemiusKeyMode.LINEAR, encrypt=True)

    def on_encrypt_quadratic(self) -> None:
        self._process(TrithemiusKeyMode.QUADRATIC, encrypt=True)

    def on_encrypt_keyword(self) -> None:
        self._process(TrithemiusKeyMode.KEYWORD, encrypt=True)

    def on_decrypt_linear(self) -> None:
        self._process(TrithemiusKeyMode.LINEAR, encrypt=False)

    def on_decrypt_quadratic(self) -> None:
        self._process(TrithemiusKeyMode.QUADRATIC, encrypt=False)

    def on_decrypt_keyword(self) -> None:
        self._process(TrithemiusKeyMode.KEYWORD, encrypt=False)

    def _process(self, mode: TrithemiusKeyMode, encrypt: bool) -> None:
        is_binary = self._state.binary_data is not None
        key = self._ask_key(mode)
        op = "Encrypted" if encrypt else "Decrypted"

        if is_binary:
            self._run_binary_cipher(
                encrypt=encrypt,
                key=key,
                encrypt_func=self._service.encrypt_binary,
                decrypt_func=self._service.decrypt_binary,
                status_msg=f"Trithemius ({mode.value}): Binary {op.lower()}",
            )
        else:
            self._run_text_cipher(
                encrypt=encrypt,
                key=key,
                encrypt_func=self._service.encrypt,
                decrypt_func=self._service.decrypt,
                status_msg=f"Trithemius ({mode.value}): {op}",
            )

    def on_attack(self) -> None:
        KnownPlaintextAttackDialog(self._master, self._service.run_all_attacks)

    def _ask_key(self, mode: TrithemiusKeyMode):
        if mode == TrithemiusKeyMode.LINEAR:
            dialog = TrithemiusLinearKeyDialog(self._master)
        elif mode == TrithemiusKeyMode.QUADRATIC:
            dialog = TrithemiusQuadraticKeyDialog(self._master)
        else:
            dialog = TrithemiusKeywordDialog(self._master)
        return dialog.result
