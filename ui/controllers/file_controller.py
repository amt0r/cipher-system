from tkinter import filedialog, messagebox

from services.file_service import FileService
from ui.app_state import AppState
from ui.editor import Editor


class FileController:
    def __init__(self, master, editor: Editor, state: AppState, file_service: FileService):
        self._master = master
        self._editor = editor
        self._state = state
        self._file_service = file_service

    def on_new(self) -> None:
        self._editor.set_editable(True)
        self._editor.clear()
        self._state.current_path = None
        self._state.binary_data = None
        self._editor.set_status("New file")

    def on_open(self) -> None:
        path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not path:
            return
        try:
            content = self._file_service.read_text(path)
            self._editor.set_editable(True)
            self._editor.set_text(content)
            self._state.current_path = path
            self._state.binary_data = None
            self._editor.set_status(f"Opened: {path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_open_binary(self) -> None:
        self._editor.set_editable(True)
        path = filedialog.askopenfilename(filetypes=[("All Files", "*.*")])
        if not path:
            return
        try:
            self._state.binary_data = self._file_service.read_binary(path)
            self._state.current_path = path
            self._editor.set_text(
                f"Binary file loaded: {path}\n"
                f"Size: {len(self._state.binary_data)} bytes"
            )
            self._editor.set_editable(False)
            self._editor.set_status(f"Binary loaded: {path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_save(self) -> None:
        if self._state.binary_data is not None:
            self._save_binary()
        else:
            self._save_text(self._state.current_path)

    def on_save_as(self) -> None:
        if self._state.binary_data is not None:
            self._save_binary(save_as=True)
        else:
            self._save_text(None)

    def _save_text(self, path: str | None) -> None:
        if not path:
            path = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
            )
        if not path:
            return
        try:
            self._file_service.write_text(path, self._editor.get_text())
            self._state.current_path = path
            self._editor.set_status(f"Saved: {path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _save_binary(self, save_as: bool = False) -> None:
        path = self._state.current_path if not save_as else None
        if not path:
            path = filedialog.asksaveasfilename(filetypes=[("All Files", "*.*")])
        if not path:
            return
        try:
            self._file_service.write_binary(path, self._state.binary_data)
            self._state.current_path = path
            self._editor.set_status(f"Binary saved: {path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_print(self) -> None:
        try:
            self._file_service.print_text(self._editor.get_text())
        except Exception as e:
            messagebox.showerror("Error", str(e))
