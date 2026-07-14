import secrets
import string

_POOL = string.ascii_letters + string.digits


def make_code(length=7) -> str:
    return "".join(secrets.choice(_POOL) for _ in range(length))
