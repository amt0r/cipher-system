from tkinter import filedialog, messagebox

import customtkinter as ctk
import tkinter as tk

from services.cipher_service import CipherService
from services.file_service import FileService
from ui.dialogs import AboutDialog, BruteForceDialog, KeyDialog
from ui.editor import Editor
from ui.menu_bar import MenuBar

from core.alphabets import MAX_KEY, MAX_BINARY_KEY


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Caesar Cipher")
        self.geometry("1000x700")
        self.minsize(800, 500)

        self._file_service = FileService()
        self._cipher_service = CipherService()
        self._current_path: str | None = None
        self._binary_data: bytes | None = None

        self.wm_iconbitmap()
        self.iconphoto(False, tk.PhotoImage(file="caesar.png"))

        self._build_ui()

    def _build_ui(self) -> None:
        MenuBar(self, self)
        self._editor = Editor(self)
        self._editor.pack(fill="both", expand=True, padx=8, pady=(4, 8))

    def on_new(self) -> None:
        self._editor.set_editable(True)
        self._editor.clear()
        self._current_path = None
        self._binary_data = None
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
            self._current_path = path
            self._binary_data = None
            self._editor.set_status(f"Opened: {path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_open_binary(self) -> None:
        path = filedialog.askopenfilename(
            filetypes=[("All Files", "*.*")]
        )
        if not path:
            return
        try:
            self._binary_data = self._file_service.read_binary(path)
            self._current_path = path
            self._editor.set_text(f"Binary file loaded: {path}\nSize: {len(self._binary_data)} bytes")
            self._editor.set_editable(False)
            self._editor.set_status(f"Binary loaded: {path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_save(self) -> None:
        if self._binary_data is not None:
            self._save_binary()
        else:
            self._save_text(self._current_path)

    def on_save_as(self) -> None:
        if self._binary_data is not None:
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
            self._current_path = path
            self._editor.set_status(f"Saved: {path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _save_binary(self, save_as: bool = False) -> None:
        path = self._current_path if not save_as else None
        if not path:
            path = filedialog.asksaveasfilename(
                filetypes=[("All Files", "*.*")]
            )
        if not path:
            return
        try:
            self._file_service.write_binary(path, self._binary_data)
            self._current_path = path
            self._editor.set_status(f"Binary saved: {path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_print(self) -> None:
        try:
            self._file_service.print_text(self._editor.get_text())
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_encrypt(self) -> None:
        if self._binary_data is not None:
            self._process_binary(encrypt=True)
        else:
            self._process_text(encrypt=True)

    def on_decrypt(self) -> None:
        if self._binary_data is not None:
            self._process_binary(encrypt=False)
        else:
            self._process_text(encrypt=False)

    def _process_text(self, encrypt: bool) -> None:
        text = self._editor.get_text()
        key = self._ask_key("Encrypt" if encrypt else "Decrypt", MAX_KEY)
        if key is None:
            return
        try:
            if encrypt:
                result = self._cipher_service.encrypt_text(text, key)
            else:
                result = self._cipher_service.decrypt_text(text, key)
            self._editor.set_text(result)
            operation = "Encrypted" if encrypt else "Decrypted"
            self._editor.set_status(f"{operation} with key {key}")
        except (ValueError, TypeError) as e:
            messagebox.showerror("Validation Error", str(e))

    def _process_binary(self, encrypt: bool) -> None:
        if self._binary_data is None:
            messagebox.showwarning("Warning", "No binary file loaded")
            return
        key = self._ask_key("Encrypt Binary" if encrypt else "Decrypt Binary", MAX_BINARY_KEY)
        if key is None:
            return
        try:
            if encrypt:
                self._binary_data = self._cipher_service.encrypt_binary(
                    self._binary_data, key
                )
            else:
                self._binary_data = self._cipher_service.decrypt_binary(
                    self._binary_data, key
                )
            operation = "encrypted" if encrypt else "decrypted"
            self._editor.clear()
            self._editor.set_status(f"Binary {operation} with key {key}")
        except (ValueError, TypeError) as e:
            messagebox.showerror("Validation Error", str(e))

    def on_brute_force(self) -> None:
        try:
            results = self._cipher_service.brute_force_attack(
                self._editor.get_text()
            )
            BruteForceDialog(self, results)
        except ValueError as e:
            messagebox.showerror("Validation Error", str(e))

    def on_about(self) -> None:
        AboutDialog(self)

    def on_exit(self) -> None:
        self.destroy()

    def _ask_key(self, operation: str, max_key: int) -> int | None:
        dialog = KeyDialog(self, title=f"{operation} - Enter Key", max_key=max_key)
        return dialog.result
