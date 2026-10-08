from core.alphabets import BINARY_ALPHABET_SIZE
from core.trithemius.cipher import TrithemiusKey


class BinaryTrithemiusCipher:
    def __init__(self, key: TrithemiusKey):
        self._key = key

    def encrypt(self, data: bytes) -> bytes:
        return bytes(
            (byte + self._key.get_shift(pos, BINARY_ALPHABET_SIZE))
            % BINARY_ALPHABET_SIZE
            for pos, byte in enumerate(data)
        )

    def decrypt(self, data: bytes) -> bytes:
        return bytes(
            (byte - self._key.get_shift(pos, BINARY_ALPHABET_SIZE))
            % BINARY_ALPHABET_SIZE
            for pos, byte in enumerate(data)
        )
