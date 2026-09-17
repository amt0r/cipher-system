from core.alphabets import MAX_KEY


class KeyValidator:
    @staticmethod
    def validate(key: int) -> None:
        if not isinstance(key, int):
            raise TypeError(f"Key must be an integer, got {type(key).__name__}")
        if key < 1 or key > MAX_KEY:
            raise ValueError(f"Key must be between 1 and {MAX_KEY}")


class DataValidator:
    @staticmethod
    def validate_text(text: str) -> None:
        if not text or not text.strip():
            raise ValueError("Text must not be empty")

    @staticmethod
    def validate_bytes(data: bytes) -> None:
        if not data:
            raise ValueError("Data must not be empty")
