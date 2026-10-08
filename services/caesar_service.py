from core.caesar import CaesarCipher, BinaryCaesarCipher
from core.caesar import CaesarBruteForceAttacker, BruteForceResult
from core.validators import DataValidator


class CaesarService:
    def __init__(self):
        self._brute_force = CaesarBruteForceAttacker()

    def encrypt_text(self, text: str, key: int) -> str:
        DataValidator.validate_text(text)
        return CaesarCipher(key).encrypt(text)

    def decrypt_text(self, text: str, key: int) -> str:
        DataValidator.validate_text(text)
        return CaesarCipher(key).decrypt(text)

    def encrypt_binary(self, data: bytes, key: int) -> bytes:
        DataValidator.validate_bytes(data)
        return BinaryCaesarCipher(key).encrypt(data)

    def decrypt_binary(self, data: bytes, key: int) -> bytes:
        DataValidator.validate_bytes(data)
        return BinaryCaesarCipher(key).decrypt(data)

    def brute_force_attack(self, text: str) -> list[BruteForceResult]:
        DataValidator.validate_text(text)
        return self._brute_force.attack(text)
