class BinaryCaesarCipher:
    def __init__(self, key: int):
        self._key = key % 256

    def encrypt(self, data: bytes) -> bytes:
        return bytes((byte + self._key) % 256 for byte in data)

    def decrypt(self, data: bytes) -> bytes:
        return bytes((byte - self._key) % 256 for byte in data)
