import customtkinter as ctk

from services.book_service import BookService
from services.caesar_service import CaesarService
from services.file_service import FileService
from services.trithemius_service import TrithemiusService
from ui.app_state import AppState
from ui.controllers.book_controller import BookController
from ui.controllers.caesar_controller import CaesarController
from ui.controllers.file_controller import FileController
from ui.controllers.trithemius_controller import TrithemiusController
from ui.dialogs import AboutDialog
from ui.editor import Editor
from ui.menu_bar import MenuBar


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Cipher System")
        self.geometry("1000x700")
        self.minsize(800, 500)

        self._state = AppState()
        
        self._file_service = FileService()
        self._caesar_service = CaesarService()
        self._trithemius_service = TrithemiusService()
        self._book_service = BookService()
        
        self._build_ui()

    def _build_ui(self) -> None:
        self._editor = Editor(self)
        self._editor.pack(fill="both", expand=True, padx=8, pady=(4, 8))

        self._file_ctrl = FileController(self, self._editor, self._state, self._file_service)
        self._caesar_ctrl = CaesarController(self, self._editor, self._state, self._caesar_service)
        self._trithemius_ctrl = TrithemiusController(self, self._editor, self._state, self._trithemius_service)
        self._book_ctrl = BookController(self, self._editor, self._state, self._book_service)

        MenuBar(
            root=self,
            file_ctrl=self._file_ctrl,
            caesar_ctrl=self._caesar_ctrl,
            trithemius_ctrl=self._trithemius_ctrl,
            book_ctrl=self._book_ctrl,
            on_about=self._on_about,
            on_exit=self._on_exit,
        )

    def _on_about(self) -> None:
        AboutDialog(self)

    def _on_exit(self) -> None:
        self.destroy()
