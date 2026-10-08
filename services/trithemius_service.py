from dataclasses import dataclass

from core.trithemius import TrithemiusCipher, TrithemiusKey, BinaryTrithemiusCipher, KnownPlaintextAttack
from core.validators import DataValidator


@dataclass
class AttackResults:
    linear: TrithemiusKey | None
    quadratic: TrithemiusKey | None
    keyword: TrithemiusKey | None


class TrithemiusService:
    def __init__(self):
        self._attack = KnownPlaintextAttack()

    def encrypt(self, text: str, key: TrithemiusKey) -> str:
        DataValidator.validate_text(text)
        return TrithemiusCipher(key).encrypt(text)

    def decrypt(self, text: str, key: TrithemiusKey) -> str:
        DataValidator.validate_text(text)
        return TrithemiusCipher(key).decrypt(text)

    def encrypt_binary(self, data: bytes, key: TrithemiusKey) -> bytes:
        DataValidator.validate_bytes(data)
        return BinaryTrithemiusCipher(key).encrypt(data)

    def decrypt_binary(self, data: bytes, key: TrithemiusKey) -> bytes:
        DataValidator.validate_bytes(data)
        return BinaryTrithemiusCipher(key).decrypt(data)

    def run_all_attacks(self, plaintext: str, ciphertext: str) -> AttackResults:
        DataValidator.validate_text(plaintext)
        DataValidator.validate_text(ciphertext)
        return AttackResults(
            linear=self._attack.attack_linear(plaintext, ciphertext),
            quadratic=self._attack.attack_quadratic(plaintext, ciphertext),
            keyword=self._attack.recover_keyword(plaintext, ciphertext),
        )
