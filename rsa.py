from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

# Generate RSA public and private keys
key = RSA.generate(2048)

private_key = key
public_key = key.publickey()

# Plaintext message
plaintext = """Computer Security Project
Group Members:
Sadeen Rahahleh
Lujain Khreisat
Jehad Almassri"""

# Encrypt plaintext using public key
cipher_encrypt = PKCS1_OAEP.new(public_key)
encrypted_message = cipher_encrypt.encrypt(plaintext.encode())

# Convert encrypted message to Base64 format
encrypted_base64 = base64.b64encode(encrypted_message).decode()

# Decrypt ciphertext using private key
cipher_decrypt = PKCS1_OAEP.new(private_key)
decrypted_message = cipher_decrypt.decrypt(
    base64.b64decode(encrypted_base64)
).decode()

# Display results
print("Original Text:")
print(plaintext)

print("\nEncrypted Text:")
print(encrypted_base64)

print("\nDecrypted Text:")
print(decrypted_message)
