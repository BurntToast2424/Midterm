import hashlib
import os
from cryptography.fernet import Fernet
import winreg

REG_PATH = r"Software\Midterm"
VALUE_NAME = "EncryptionKey"

def hash_with_salt(message, salt):
    return hashlib.sha256(salt + message.encode()).hexdigest()

def encrypt_message(message):
    key = get_or_create_key()
    cipher = Fernet(key)
    return cipher.encrypt(message.encode())

def decrypt_message(encrypted_message):
    key = read_key()
    if key is None:
        raise ValueError("Encryption key not found.")
    cipher = Fernet(key)
    return cipher.decrypt(encrypted_message).decode()

def store_key(key):
    handle = winreg.CreateKey(winreg.HKEY_CURRENT_USER, REG_PATH)
    winreg.SetValueEx(handle, VALUE_NAME, 0, winreg.REG_BINARY, key)
    winreg.CloseKey(handle)

def read_key():
    handle = winreg.CreateKey(winreg.HKEY_CURRENT_USER, REG_PATH)
    try:
        key = winreg.QueryValueEx(handle, VALUE_NAME)
        return key[0]
    except FileNotFoundError:
        return None
    finally:
        winreg.CloseKey(handle)

def get_or_create_key():
    key = read_key()
    if key is not None:
        return key
    else:
        new_key = Fernet.generate_key()
        store_key(new_key)
        return new_key

def main():
    message = input("Enter message: ")
    salt = os.urandom(16)
    message_hash = hash_with_salt(message, salt)
    print("Message Hash:", message_hash)
    encrypted_message = encrypt_message(message)
    print("Encrypted Message:", encrypted_message)
    decrypted_message = decrypt_message(encrypted_message)
    print("Decrypted Message:", decrypted_message)
    if message_hash == hash_with_salt(decrypted_message, salt):
        print("Hash matches.")
    else:
        print("Hash does not match.")

if __name__ == "__main__":
    main()