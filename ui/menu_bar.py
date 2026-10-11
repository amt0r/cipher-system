import tkinter as tk


class MenuBar:
    def __init__(
        self, root: tk.Tk, file_ctrl, caesar_ctrl, trithemius_ctrl, book_ctrl, on_about, on_exit
    ):
        self._root = root
        self._menu = tk.Menu(root)
        self._build_file_menu(file_ctrl, on_exit)
        self._build_caesar_menu(caesar_ctrl)
        self._build_trithemius_menu(trithemius_ctrl)
        self._build_book_menu(book_ctrl)
        self._build_help_menu(on_about)
        root.config(menu=self._menu)

    def _bind(self, sequence: str, command) -> None:
        self._root.bind(sequence, lambda _: command())

    def _build_file_menu(self, cb, on_exit) -> None:
        menu = tk.Menu(self._menu, tearoff=0)

        menu.add_command(label="New", accelerator="Ctrl+N", command=cb.on_new)
        self._bind("<Control-n>", cb.on_new)

        menu.add_command(
            label="Open Text File", accelerator="Ctrl+O", command=cb.on_open
        )
        self._bind("<Control-o>", cb.on_open)

        menu.add_command(
            label="Open Binary File",
            accelerator="Ctrl+Shift+O",
            command=cb.on_open_binary,
        )
        self._bind("<Control-Shift-O>", cb.on_open_binary)

        menu.add_separator()

        menu.add_command(label="Save", accelerator="Ctrl+S", command=cb.on_save)
        self._bind("<Control-s>", cb.on_save)

        menu.add_command(
            label="Save As...", accelerator="Ctrl+Shift+S", command=cb.on_save_as
        )
        self._bind("<Control-Shift-S>", cb.on_save_as)

        menu.add_separator()

        menu.add_command(label="Print", accelerator="Ctrl+P", command=cb.on_print)
        self._bind("<Control-p>", cb.on_print)

        menu.add_separator()

        menu.add_command(label="Exit", accelerator="Alt+F4", command=on_exit)

        self._menu.add_cascade(label="File", menu=menu)


    def _build_caesar_menu(self, cb) -> None:
        menu = tk.Menu(self._menu, tearoff=0)

        menu.add_command(label="Encrypt", command=cb.on_encrypt)

        menu.add_command(label="Decrypt", command=cb.on_decrypt)
        menu.add_separator()

        menu.add_command(
            label="Brute Force Attack", command=cb.on_brute_force
        )

        self._menu.add_cascade(label="Caesar Cipher", menu=menu)


    def _build_trithemius_menu(self, cb) -> None:
        menu = tk.Menu(self._menu, tearoff=0)

        enc_menu = tk.Menu(menu, tearoff=0)
        enc_menu.add_command(
            label="Linear (A * p + B)", command=cb.on_encrypt_linear
        )
        enc_menu.add_command(
            label="Quadratic (A * p^2 + B * p + C)",
            command=cb.on_encrypt_quadratic,
        )
        enc_menu.add_command(label="Keyword", command=cb.on_encrypt_keyword)
        menu.add_cascade(label="Encrypt", menu=enc_menu)

        dec_menu = tk.Menu(menu, tearoff=0)
        dec_menu.add_command(
            label="Linear (A * p + B)", command=cb.on_decrypt_linear
        )
        dec_menu.add_command(
            label="Quadratic (A * p^2 + B * p + C)",
            command=cb.on_decrypt_quadratic,
        )
        dec_menu.add_command(label="Keyword", command=cb.on_decrypt_keyword)
        menu.add_cascade(label="Decrypt", menu=dec_menu)

        menu.add_separator()

        menu.add_command(
            label="Known-Plaintext Attack", command=cb.on_attack
        )

        self._menu.add_cascade(label="Trithemius Cipher", menu=menu)


    def _build_book_menu(self, cb) -> None:
        menu = tk.Menu(self._menu, tearoff=0)

        menu.add_command(label="Encrypt", command=cb.on_encrypt)
        menu.add_command(label="Decrypt", command=cb.on_decrypt)

        self._menu.add_cascade(label="Book Cipher", menu=menu)


    def _build_help_menu(self, on_about) -> None:
        menu = tk.Menu(self._menu, tearoff=0)

        menu.add_command(label="About Developer", accelerator="F1", command=on_about)
        self._bind("<F1>", on_about)

        self._menu.add_cascade(label="Help", menu=menu)
