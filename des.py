from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import base64

# Plaintext message
plaintext = """Computer Security Project
Group Members:
Sadeen Rahahleh
Lujain Khreisat
Jehad Almassri"""

# DES key must contain exactly 8 bytes
key = b"SecKey12"

# Create DES cipher object
cipher = DES.new(key, DES.MODE_ECB)

# Encrypt plaintext
padded_text = pad(plaintext.encode(), DES.block_size)
encrypted_text = cipher.encrypt(padded_text)

# Convert encrypted text to Base64 format
encrypted_base64 = base64.b64encode(encrypted_text).decode()

# Decrypt ciphertext
decrypted_text = unpad(cipher.decrypt(encrypted_text), DES.block_size).decode()

# Display results
print("Original Text:")
print(plaintext)

print("\nEncrypted Text:")
print(encrypted_base64)

print("\nDecrypted Text:")
print(decrypted_text)
