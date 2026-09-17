from dataclasses import dataclass

from core.alphabets import MAX_KEY
from core.cipher import CaesarCipher


@dataclass(frozen=True)
class BruteForceResult:
    key: int
    decrypted_text: str


class BruteForceAttacker:
    def attack(self, ciphertext: str) -> list[BruteForceResult]:
        return [
            BruteForceResult(
                key=key,
                decrypted_text=CaesarCipher(key).decrypt(ciphertext)
            )
            for key in range(1, MAX_KEY + 1)
        ]