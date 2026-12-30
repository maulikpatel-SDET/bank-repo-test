"""Demo Bank CONTROL file: never changed. It must stay RSA after every scan."""
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

key = rsa.generate_private_key(public_exponent=65537, key_size=3072)
signature = key.sign(b"control", padding.PKCS1v15(), hashes.SHA256())
print("control OK, signature bytes:", len(signature))
