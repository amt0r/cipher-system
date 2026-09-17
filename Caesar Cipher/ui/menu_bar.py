import tkinter as tk


class MenuBar:
    def __init__(self, root: tk.Tk, callback):
        self._menu = tk.Menu(root)
        self._build_file_menu(callback)
        self._build_cipher_menu(callback)
        self._build_help_menu(callback)
        root.config(menu=self._menu)

    def _build_file_menu(self, cb) -> None:
        menu = tk.Menu(self._menu, tearoff=0)
        menu.add_command(label="New", command=cb.on_new)
        menu.add_command(label="Open Text File" , command=cb.on_open)
        menu.add_command(label="Open Binary File", command=cb.on_open_binary)
        menu.add_separator()
        menu.add_command(label="Save", command=cb.on_save)
        menu.add_command(label="Save As...", command=cb.on_save_as)
        menu.add_separator()
        menu.add_command(label="Print", command=cb.on_print)
        menu.add_separator()
        menu.add_command(label="Exit", command=cb.on_exit)
        self._menu.add_cascade(label="File", menu=menu)

    def _build_cipher_menu(self, cb) -> None:
        menu = tk.Menu(self._menu, tearoff=0)
        menu.add_command(label="Encrypt Text", command=cb.on_encrypt)
        menu.add_command(label="Decrypt Text", command=cb.on_decrypt)
        menu.add_separator()
        menu.add_command(label="Encrypt Binary File", command=cb.on_encrypt_binary)
        menu.add_command(label="Decrypt Binary File", command=cb.on_decrypt_binary)
        menu.add_separator()
        menu.add_command(label="Brute Force Attack", command=cb.on_brute_force)
        self._menu.add_cascade(label="Cipher", menu=menu)

    def _build_help_menu(self, cb) -> None:
        menu = tk.Menu(self._menu, tearoff=0)
        menu.add_command(label="About Developer", command=cb.on_about)
        self._menu.add_cascade(label="Help", menu=menu)
