from __future__ import annotations

import random
from collections import defaultdict


class BookCipher:
    def __init__(self, poem: str, *, cols: int = 10) -> None:
        self._cols = cols
        self._grid: list[list[str]] = self._build_grid(poem, cols)
        self._char_coords: dict[str, list[tuple[int, int]]] = self._build_index(self._grid)

    @staticmethod
    def _build_grid(poem: str, cols: int) -> list[list[str]]:
        letters = [ch.upper() for ch in poem if ch.isalpha()]
        grid: list[list[str]] = []
        for i in range(0, len(letters), cols):
            row = letters[i : i + cols]
            grid.append(row)
        return grid

    @staticmethod
    def _build_index(grid: list[list[str]]) -> dict[str, list[tuple[int, int]]]:
        index: dict[str, list[tuple[int, int]]] = defaultdict(list)
        for r, row in enumerate(grid):
            for c, ch in enumerate(row):
                index[ch].append((r, c))
        return index

    def encrypt(self, plaintext: str) -> str:
        tokens: list[str] = []
        for ch in plaintext:
            upper = ch.upper()
            coords = self._char_coords.get(upper)
            if coords:
                r, c = random.choice(coords)
                tokens.append(f"{r + 1}/{c + 1}")
            else:
                tokens.append("-")
        return ", ".join(tokens)

    def decrypt(self, ciphertext: str) -> str:
        parts = [t.strip() for t in ciphertext.split(",")]
        result: list[str] = []
        for token in parts:
            if not token or token == "-":
                result.append("-")
                continue
            row_str, col_str = token.split("/")
            r = int(row_str.strip()) - 1
            c = int(col_str.strip()) - 1
            if 0 <= r < len(self._grid) and 0 <= c < len(self._grid[r]):
                result.append(self._grid[r][c])
            else:
                result.append("?")
        return "".join(result)