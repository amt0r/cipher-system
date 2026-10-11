from core.alphabets import ALPHABETS


class KeyValidator:
    @staticmethod
    def validate_str(raw: str, max_key: int) -> int:
        cleaned = raw.strip()
        if not cleaned:
            raise ValueError("Please enter a key")
        try:
            key = int(cleaned)
        except ValueError:
            raise ValueError("Key must be an integer")

        if key < 1 or key > max_key:
            raise ValueError(f"Key must be between 1 and {max_key}")

        return key


class TrithemiusKeyValidator:
    @staticmethod
    def validate_int(raw: str, name: str) -> int:
        cleaned = raw.strip()
        if not cleaned:
            raise ValueError(f"Please enter {name}")
        try:
            return int(cleaned)
        except ValueError:
            raise ValueError(f"{name} must be an integer")

    @staticmethod
    def validate_keyword(raw: str) -> str:
        cleaned = raw.strip()
        if not cleaned:
            raise ValueError("Please enter a keyword")
        all_chars = set()
        for upper, lower in ALPHABETS:
            all_chars.update(upper)
            all_chars.update(lower)
        for ch in cleaned:
            if ch not in all_chars:
                raise ValueError(f"Character '{ch}' is not in a supported alphabet")
        return cleaned


class DataValidator:
    @staticmethod
    def validate_text(text: str) -> None:
        if not text or not text.strip():
            raise ValueError("Text must not be empty")

    @staticmethod
    def validate_bytes(data: bytes) -> None:
        if not data:
            raise ValueError("Data must not be empty")


class BookCipherValidator:
    @staticmethod
    def validate_poem(raw: str) -> str:
        cleaned = raw.strip()
        if not cleaned:
            raise ValueError("Poem (key) must not be empty")
        letters = [ch for ch in cleaned if ch.isalpha()]
        if not letters:
            raise ValueError("Poem must contain at least one letter")
        return cleaned

    @staticmethod
    def validate_ciphertext(raw: str) -> str:
        import re
        cleaned = raw.strip()
        if not cleaned:
            raise ValueError("Ciphertext must not be empty")
        if not re.search(r'\d{1,2}/\d{1,2}', cleaned):
            raise ValueError(
                "Ciphertext does not contain valid coordinates "
                "(expected format: R/C, R/C, ...)"
            )
        return cleaned

    @staticmethod
    def validate_cols(raw: str) -> int:
        cleaned = raw.strip()
        if not cleaned:
            raise ValueError("Grid columns must not be empty")
        try:
            cols = int(cleaned)
        except ValueError:
            raise ValueError("Grid columns must be an integer")
        if cols < 1 or cols > 99:
            raise ValueError("Grid columns must be between 1 and 99")
        return cols
