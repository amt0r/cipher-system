from core.alphabets import MAX_KEY


class KeyValidator:
    @staticmethod
    def validate_str(raw: str) -> int:
        cleaned = raw.strip()
        if not cleaned:
            raise ValueError("Please enter a key")
        try:
            key = int(cleaned)
        except ValueError:
            raise ValueError("Key must be an integer")
            
        if key < 1 or key > MAX_KEY:
            raise ValueError(f"Key must be between 1 and {MAX_KEY}")
            
        return key


class DataValidator:
    @staticmethod
    def validate_text(text: str) -> None:
        if not text or not text.strip():
            raise ValueError("Text must not be empty")

    @staticmethod
    def validate_bytes(data: bytes) -> None:
        if not data:
            raise ValueError("Data must not be empty")
