from core.alphabets import find_alphabet


class CaesarCipher:
    def __init__(self, key: int):
        self._key = key

    def encrypt(self, plaintext: str) -> str:
        return self._transform(plaintext, self._key)

    def decrypt(self, ciphertext: str) -> str:
        return self._transform(ciphertext, -self._key)

    @staticmethod
    def _transform(text: str, shift: int) -> str:
        result = []
        for char in text:
            found = find_alphabet(char)
            if found is None:
                result.append(char)
                continue
            alphabet, index = found
            new_index = (index + shift) % len(alphabet)
            result.append(alphabet[new_index])
        return "".join(result)
