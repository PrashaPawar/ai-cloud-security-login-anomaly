from cryptography.fernet import Fernet
import hashlib

def generate_dynamic_key(user_id, risk_score):
    raw_key = f"{user_id}-{risk_score}".encode()
    hashed = hashlib.sha256(raw_key).digest()
    return Fernet(Fernet.generate_key())

def encrypt_file(data, fernet):
    return fernet.encrypt(data)

def decrypt_file(data, fernet):
    return fernet.decrypt(data)
