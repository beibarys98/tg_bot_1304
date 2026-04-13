import random
import string


def generate_numeric_code(length: int = 8) -> str:
    return "".join(random.choices(string.digits, k=length))


def normalize_text(value: str) -> str:
    return (value or "").strip()