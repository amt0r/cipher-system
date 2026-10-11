from core.book import BookCipher
from core.validators import BookCipherValidator, DataValidator


class BookService:
    def encrypt(self, text: str, poem: str, cols: int = 10) -> str:
        DataValidator.validate_text(text)
        BookCipherValidator.validate_poem(poem)
        return BookCipher(poem, cols=cols).encrypt(text)

    def decrypt(self, ciphertext: str, poem: str, cols: int = 10) -> str:
        BookCipherValidator.validate_ciphertext(ciphertext)
        BookCipherValidator.validate_poem(poem)
        return BookCipher(poem, cols=cols).decrypt(ciphertext)
