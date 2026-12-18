import base64
import hashlib
import secrets


def hash_sha256(value: str) -> bytes:
    return hashlib.sha256(value.encode("utf-8")).digest()


def random_bytes_as_text(n: int) -> str:
    return base64.b64encode(secrets.token_bytes(n)).decode()
