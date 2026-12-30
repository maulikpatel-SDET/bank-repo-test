"""Demo Bank: signs an invoice and checks the signature. STEP 1: RSA-2048."""
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def new_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def sign_invoice(key, invoice: bytes) -> bytes:
    return key.sign(invoice, padding.PKCS1v15(), hashes.SHA256())


def check_invoice(public_key, signature: bytes, invoice: bytes) -> None:
    public_key.verify(signature, invoice, padding.PKCS1v15(), hashes.SHA256())


if __name__ == "__main__":
    k = new_key()
    s = sign_invoice(k, b"invoice 1001")
    check_invoice(k.public_key(), s, b"invoice 1001")
    print("invoice OK, signature bytes:", len(s))
