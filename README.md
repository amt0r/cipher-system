# Cipher System

A Python desktop GUI application built with `CustomTkinter` implementing classical encryption algorithms (Caesar, Trithemius, and Book ciphers) and cryptanalysis tools, with support for English and Ukrainian alphabets as well as binary files.

![Cipher System](docs/screenshot.png)

## Features

### Caesar Cipher
- **Text Encryption & Decryption**: Supports keys `1`–`32` across both the 26-letter English and 33-letter Ukrainian alphabets, preserving letter case and non-alphabetic characters.
- **Binary File Encryption & Decryption**: Byte-level shift encryption/decryption supporting keys `1`–`255`.
- **Brute Force Attack**: Generates and previews decrypted candidates across all possible keys.

### Trithemius Cipher
- **Position-Dependent Encryption & Decryption**: Works on both text (English and Ukrainian alphabets) and raw binary files.
- **Three Key Modes**:
  - **Linear**: `k = A * p + B`
  - **Quadratic**: `k = A * p² + B * p + C`
  - **Keyword**: Repeating passphrase shift
- **Known-Plaintext Attack**: Recovers linear coefficients, quadratic coefficients, or the keyword from a known plaintext/ciphertext pair.

### Book Cipher
- **Homophonic Coordinate Encryption**: Builds a letter grid from a poem or key text with configurable column width (`1`–`99`, default `10`) and encodes characters as `row/col` coordinates.
- **Decryption**: Reconstructs characters from `row/col` coordinate pairs using the same poem key and grid column count.

### Editor & File Management
- Create new documents, open and save UTF-8 text files, or load and save raw binary files.
- Print text documents (Windows).
- Dark green `CustomTkinter` interface with a live status bar and keyboard shortcuts.

## Project Structure

```text
.
├── main.py                  # Application entry point
├── requirements.txt         # Python dependencies
├── docs/
│   └── screenshot.png       # Application screenshot
├── core/
│   ├── alphabets.py         # English, Ukrainian, and binary alphabet definitions
│   ├── validators.py        # Input, key, and data validators
│   ├── caesar/              # Caesar cipher, binary cipher, and brute-force attacker
│   ├── trithemius/          # Trithemius cipher, binary cipher, and known-plaintext attack
│   └── book/                # Grid-based book cipher
├── services/                # Application service layer (file, caesar, trithemius, book)
└── ui/
    ├── app.py               # Main CTk application window
    ├── app_state.py         # Active file path and binary mode state
    ├── base_dialog.py       # Base modal and input dialog classes
    ├── editor.py            # Text editor and status bar widget
    ├── inputs.py            # Styled entry and text area components
    ├── menu_bar.py          # Top menu bar and shortcut bindings
    ├── theme.py             # Dark mode and font configuration
    ├── controllers/         # UI controllers for files and ciphers
    └── dialogs/             # Cipher key, attack, book key, and About dialogs
```

## Getting Started

### Prerequisites
- Python 3.10+

### Installation
```bash
pip install -r requirements.txt
```

### Run
```bash
python main.py
```

## Keyboard Shortcuts

| Shortcut | Action |
| --- | --- |
| `Ctrl+N` | New file |
| `Ctrl+O` | Open text file |
| `Ctrl+Shift+O` | Open binary file |
| `Ctrl+S` | Save |
| `Ctrl+Shift+S` | Save As |
| `Ctrl+P` | Print |
| `F1` | About Developer |
| `Alt+F4` | Exit |
