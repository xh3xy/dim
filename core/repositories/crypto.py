import hashlib

def hash_sha256(value: str) -> bytes:
    return hashlib.sha256(value.encode('utf-8')).digest()
