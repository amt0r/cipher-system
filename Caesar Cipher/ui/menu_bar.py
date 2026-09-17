import tkinter as tk


class MenuBar:
    def __init__(self, root: tk.Tk, callback):
        self._root = root
        self._menu = tk.Menu(root)
        self._build_file_menu(callback)
        self._build_cipher_menu(callback)
        self._build_help_menu(callback)
        root.config(menu=self._menu)

    def _bind(self, sequence: str, command) -> None:
        self._root.bind(sequence, lambda _: command())

    def _build_file_menu(self, cb) -> None:
        menu = tk.Menu(self._menu, tearoff=0)

        menu.add_command(label="New", accelerator="Ctrl+N", command=cb.on_new)
        self._bind("<Control-n>", cb.on_new)

        menu.add_command(label="Open Text File", accelerator="Ctrl+O", command=cb.on_open)
        self._bind("<Control-o>", cb.on_open)

        menu.add_command(label="Open Binary File", accelerator="Ctrl+Shift+O", command=cb.on_open_binary)
        self._bind("<Control-Shift-O>", cb.on_open_binary)

        menu.add_separator()

        menu.add_command(label="Save", accelerator="Ctrl+S", command=cb.on_save)
        self._bind("<Control-s>", cb.on_save)

        menu.add_command(label="Save As...", accelerator="Ctrl+Shift+S", command=cb.on_save_as)
        self._bind("<Control-Shift-S>", cb.on_save_as)

        menu.add_separator()

        menu.add_command(label="Print", accelerator="Ctrl+P", command=cb.on_print)
        self._bind("<Control-p>", cb.on_print)

        menu.add_separator()

        menu.add_command(label="Exit", accelerator="Alt+F4", command=cb.on_exit)

        self._menu.add_cascade(label="File", menu=menu)

    def _build_cipher_menu(self, cb) -> None:
        menu = tk.Menu(self._menu, tearoff=0)

        menu.add_command(label="Encrypt", accelerator="Ctrl+E", command=cb.on_encrypt)
        self._bind("<Control-e>", cb.on_encrypt)

        menu.add_command(label="Decrypt", accelerator="Ctrl+D", command=cb.on_decrypt)
        self._bind("<Control-d>", cb.on_decrypt)

        menu.add_separator()

        menu.add_command(label="Brute Force Attack", accelerator="Ctrl+B", command=cb.on_brute_force)
        self._bind("<Control-b>", cb.on_brute_force)

        self._menu.add_cascade(label="Cipher", menu=menu)

    def _build_help_menu(self, cb) -> None:
        menu = tk.Menu(self._menu, tearoff=0)

        menu.add_command(label="About Developer", accelerator="F1", command=cb.on_about)
        self._bind("<F1>", cb.on_about)

        self._menu.add_cascade(label="Help", menu=menu)
