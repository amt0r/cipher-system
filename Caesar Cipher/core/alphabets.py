ENGLISH_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ENGLISH_LOWER = "abcdefghijklmnopqrstuvwxyz"
UKRAINIAN_UPPER = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ"
UKRAINIAN_LOWER = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"

ALPHABETS = [
    (ENGLISH_UPPER, ENGLISH_LOWER),
    (UKRAINIAN_UPPER, UKRAINIAN_LOWER),
]

MAX_KEY = max(len(ENGLISH_UPPER), len(UKRAINIAN_UPPER)) - 1