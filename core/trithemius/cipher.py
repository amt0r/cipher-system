from enum import Enum

from core.alphabets import ALPHABETS


class TrithemiusKeyMode(Enum):
    LINEAR = "linear"
    QUADRATIC = "quadratic"
    KEYWORD = "keyword"


class TrithemiusKey:
    def __init__(
        self,
        mode: TrithemiusKeyMode,
        *,
        a: int = 0,
        b: int = 0,
        c: int = 0,
        keyword: str = "",
    ):
        self.mode = mode
        self.a = a
        self.b = b
        self.c = c
        self.keyword = keyword

    def get_shift(self, position: int, alphabet_size: int) -> int:
        if self.mode == TrithemiusKeyMode.LINEAR:
            return (self.a * position + self.b) % alphabet_size
        elif self.mode == TrithemiusKeyMode.QUADRATIC:
            return (
                self.a * position * position + self.b * position + self.c
            ) % alphabet_size
        else:
            kw_char = self.keyword[position % len(self.keyword)]
            for upper, lower in ALPHABETS:
                if kw_char in upper:
                    return upper.index(kw_char) % alphabet_size
                if kw_char in lower:
                    return lower.index(kw_char) % alphabet_size
            return 0


class TrithemiusCipher:
    def __init__(self, key: TrithemiusKey):
        self._key = key

    def encrypt(self, plaintext: str) -> str:
        return self._process(plaintext, encrypt=True)

    def decrypt(self, ciphertext: str) -> str:
        return self._process(ciphertext, encrypt=False)

    def _process(self, text: str, encrypt: bool) -> str:
        result: list[str] = []
        position = 0
        for char in text:
            transformed = False
            for upper, lower in ALPHABETS:
                n = len(upper)
                if char in upper:
                    idx = upper.index(char)
                    shift = self._key.get_shift(position, n)
                    new_idx = (idx + shift) % n if encrypt else (idx - shift) % n
                    result.append(upper[new_idx])
                    transformed = True
                    position += 1
                    break
                elif char in lower:
                    idx = lower.index(char)
                    shift = self._key.get_shift(position, n)
                    new_idx = (idx + shift) % n if encrypt else (idx - shift) % n
                    result.append(lower[new_idx])
                    transformed = True
                    position += 1
                    break
            if not transformed:
                result.append(char)
        return "".join(result)
