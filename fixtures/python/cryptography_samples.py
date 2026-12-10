import os

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

data = b"CBOM fixture"

key = os.urandom(32)
nonce = os.urandom(12)
cipher = Cipher(algorithms.AES(key), modes.GCM(nonce))
encryptor = cipher.encryptor()
ciphertext = encryptor.update(data) + encryptor.finalize()

decipher = Cipher(algorithms.AES(key), modes.GCM(nonce, encryptor.tag))
decryptor = decipher.decryptor()
if decryptor.update(ciphertext) + decryptor.finalize() != data:
    raise RuntimeError("AES-GCM round trip failed")

private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
signature = private_key.sign(data, padding.PKCS1v15(), hashes.SHA256())
private_key.public_key().verify(signature, data, padding.PKCS1v15(), hashes.SHA256())
print("AES-GCM round trip and RSA signature verified.")
