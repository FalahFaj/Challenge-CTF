import os
import random
from hashlib import sha256
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

def get_key() -> bytes:
    key = random.randbytes(3)
    return sha256(key).digest()[:16]

def encrypt():
    with open("file", "rb") as f:
        plaintext = f.read()

    key = get_key()
    iv = os.urandom(16)

    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    ciphertext = cipher.encrypt(pad(plaintext, 16))

    with open("output.txt", "w") as f:
        f.write(f"iv = '{iv.hex()}'\n")
        f.write(f"ciphertext = '{ciphertext.hex()}'\n")

if __name__ == "__main__":
    encrypt()