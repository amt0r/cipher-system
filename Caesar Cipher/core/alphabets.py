ENGLISH_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ENGLISH_LOWER = "abcdefghijklmnopqrstuvwxyz"
UKRAINIAN_UPPER = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ"
UKRAINIAN_LOWER = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"

ALPHABETS = [
    (ENGLISH_UPPER, ENGLISH_LOWER),
    (UKRAINIAN_UPPER, UKRAINIAN_LOWER),
]

MAX_KEY = max(len(ENGLISH_UPPER), len(UKRAINIAN_UPPER)) - 1


def find_alphabet(char: str) -> tuple[str, int] | None:
    for upper, lower in ALPHABETS:
        if char in upper:
            return upper, upper.index(char)
        if char in lower:
            return lower, lower.index(char)
    return None
