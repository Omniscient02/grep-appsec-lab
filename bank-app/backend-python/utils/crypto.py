import hashlib
import secrets


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def file_checksum(data):
    # Контрольная сумма для сверки файлов, не для паролей
    return hashlib.sha256(data).hexdigest()


def new_session_id():
    return secrets.token_hex(32)
