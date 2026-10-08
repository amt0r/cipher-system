from core.alphabets import ALPHABETS, MAX_KEY

_ENCRYPT_CACHE: dict[int, dict[int, str]] = {}
_DECRYPT_CACHE: dict[int, dict[int, str]] = {}


def _build_table(shift: int) -> dict[int, str]:
    mapping = {}
    for upper, lower in ALPHABETS:
        n = len(upper)
        for i in range(n):
            new_index = (i + shift) % n
            mapping[ord(upper[i])] = upper[new_index]
            mapping[ord(lower[i])] = lower[new_index]
    return mapping


for k in range(1, MAX_KEY + 1):
    _ENCRYPT_CACHE[k] = _build_table(k)
    _DECRYPT_CACHE[k] = _build_table(-k)


class CaesarCipher:
    def __init__(self, key: int):
        self._key = key
        self._encrypt_table = _ENCRYPT_CACHE[key]
        self._decrypt_table = _DECRYPT_CACHE[key]

    def encrypt(self, plaintext: str) -> str:
        return plaintext.translate(self._encrypt_table)

    def decrypt(self, ciphertext: str) -> str:
        return ciphertext.translate(self._decrypt_table)
