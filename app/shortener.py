import random
import string
from collections.abc import Callable

from app.config import settings

ALPHABET = string.ascii_letters + string.digits


def generate_code(length: int = settings.CODE_LENGTH) -> str:
    return ''.join(random.choices(ALPHABET, k=length))


def generate_unique_code(
    exists_func: Callable[[str], bool],
    max_attempts: int = 5,
) -> str:
    for _ in range(max_attempts):
        code = generate_code()
        if not exists_func(code):
            return code

    raise RuntimeError('Failed to generate unique short code')
