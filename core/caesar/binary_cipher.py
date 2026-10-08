from core.alphabets import BINARY_ALPHABET_SIZE


class BinaryCaesarCipher:
    def __init__(self, key: int):
        self._key = key % BINARY_ALPHABET_SIZE

    def encrypt(self, data: bytes) -> bytes:
        return bytes((byte + self._key) % BINARY_ALPHABET_SIZE for byte in data)

    def decrypt(self, data: bytes) -> bytes:
        return bytes((byte - self._key) % BINARY_ALPHABET_SIZE for byte in data)
