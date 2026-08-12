import hashlib, hmac, secrets

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def verify_password(password: str, stored_hash: str) -> bool:
    return hmac.compare_digest(hash_password(password), stored_hash)

def demo_token(user_id: int) -> str:
    return f"pw-demo-{user_id}-{secrets.token_hex(12)}"
