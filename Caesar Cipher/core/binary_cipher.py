from core.alphabets import MAX_BINARY_KEY

class BinaryCaesarCipher:
    def __init__(self, key: int):
        self._key = key % (MAX_BINARY_KEY + 1)

    def encrypt(self, data: bytes) -> bytes:
        return bytes((byte + self._key) % (MAX_BINARY_KEY + 1) for byte in data)

    def decrypt(self, data: bytes) -> bytes:
        return bytes((byte - self._key) % (MAX_BINARY_KEY + 1) for byte in data)
