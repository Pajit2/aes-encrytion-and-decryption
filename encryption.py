
import base64
import binascii
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


def generate_key(key_length=32):

    if key_length not in (16, 24, 32):
        raise ValueError("AES key length must be 16, 24, or 32 bytes.")
    return get_random_bytes(key_length)


def validate_key_hex(key_hex):

    try:
        key = bytes.fromhex(key_hex)
    except (ValueError, TypeError) as error:
        raise ValueError("The key must contain hexadecimal characters only.") from error

    if len(key) not in (16, 24, 32):
        raise ValueError(
            "Invalid key length. Enter 32, 48, or 64 hexadecimal characters."
        )
    return key


def encrypt_message(plaintext, key):

    if not isinstance(plaintext, str):
        raise ValueError("Plaintext must be a string.")

    nonce = get_random_bytes(12)  # A fresh 96-bit nonce for each encryption.
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode("utf-8"))

    combined = nonce + tag + ciphertext
    return base64.b64encode(combined).decode("ascii")


def decrypt_message(encoded_ciphertext, key):

    try:
        combined = base64.b64decode(encoded_ciphertext, validate=True)
    except (binascii.Error, ValueError) as error:
        raise ValueError("Ciphertext is not valid Base64.") from error

    # 12-byte nonce + 16-byte GCM tag are required.
    if len(combined) < 28:
        raise ValueError("Ciphertext is too short or incomplete.")

    nonce = combined[:12]
    tag = combined[12:28]
    ciphertext = combined[28:]

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    try:
        plaintext_bytes = cipher.decrypt_and_verify(ciphertext, tag)
    except ValueError as error:
        raise ValueError(
            "Authentication failed. Check the secret key and ciphertext."
        ) from error

    try:
        return plaintext_bytes.decode("utf-8")
    except UnicodeDecodeError as error:
        raise ValueError("Decrypted data is not valid UTF-8 text.") from error
