from pwdlib import PasswordHash
from config import ADMIN_PASSWORD_HASH

password_hasher = PasswordHash.recommended()


def check_credentials(username: str, password: str) -> bool:
    password_ok = password_hasher.verify(password, ADMIN_PASSWORD_HASH)  
    return username == "admin" and password_ok