from dataclasses import dataclass

from core.alphabets import MAX_KEY
from core.cipher import CaesarCipher


@dataclass(frozen=True)
class BruteForceResult:
    key: int
    decrypted_text: str


class BruteForceAttacker:
    def attack(self, ciphertext: str) -> list[BruteForceResult]:
        results = []
        for key in range(1, MAX_KEY + 1):
            cipher = CaesarCipher(key)
            decrypted = cipher.decrypt(ciphertext)
            results.append(BruteForceResult(key=key, decrypted_text=decrypted))
        return results
