from core.binary_cipher import BinaryCaesarCipher
from core.brute_force import BruteForceAttacker, BruteForceResult
from core.cipher import CaesarCipher
from core.validators import DataValidator, KeyValidator


class CipherService:
    def __init__(self):
        self._key_validator = KeyValidator()
        self._data_validator = DataValidator()
        self._brute_force = BruteForceAttacker()

    def encrypt_text(self, text: str, key: int) -> str:
        self._key_validator.validate(key)
        self._data_validator.validate_text(text)
        return CaesarCipher(key).encrypt(text)

    def decrypt_text(self, text: str, key: int) -> str:
        self._key_validator.validate(key)
        self._data_validator.validate_text(text)
        return CaesarCipher(key).decrypt(text)

    def encrypt_binary(self, data: bytes, key: int) -> bytes:
        self._key_validator.validate(key)
        self._data_validator.validate_bytes(data)
        return BinaryCaesarCipher(key).encrypt(data)

    def decrypt_binary(self, data: bytes, key: int) -> bytes:
        self._key_validator.validate(key)
        self._data_validator.validate_bytes(data)
        return BinaryCaesarCipher(key).decrypt(data)

    def brute_force_attack(self, text: str) -> list[BruteForceResult]:
        self._data_validator.validate_text(text)
        return self._brute_force.attack(text)
