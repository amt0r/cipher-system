from services.book_service import BookService
from ui.app_state import AppState
from ui.controllers.base_cipher_controller import BaseCipherController, safe_cipher_action
from ui.dialogs.book_dialogs import BookPoemDialog
from ui.editor import Editor


class BookController(BaseCipherController):
    def __init__(self, master, editor: Editor, state: AppState, service: BookService):
        super().__init__(master, editor, state)
        self._service = service

    def on_encrypt(self) -> None:
        self._process(encrypt=True)

    def on_decrypt(self) -> None:
        self._process(encrypt=False)

    @safe_cipher_action
    def _process(self, encrypt: bool) -> None:
        if self._state.is_binary:
            raise ValueError("Book cipher does not support binary files")

        title = f"Book Cipher {'Encrypt' if encrypt else 'Decrypt'}"
        dialog = BookPoemDialog(self._master, title=title)
        if dialog.result is None:
            return
        poem, cols = dialog.result

        text = self._editor.get_text()
        op = "Encrypted" if encrypt else "Decrypted"
        result = (
            self._service.encrypt(text, poem, cols)
            if encrypt
            else self._service.decrypt(text, poem, cols)
        )
        self._editor.set_text(result)
        self._editor.set_status(f"Book Cipher: {op}")
