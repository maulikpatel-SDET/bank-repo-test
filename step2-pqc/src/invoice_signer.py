"""Demo Bank: signs an invoice and checks the signature. STEP 2: ML-DSA-65."""
from cryptography.hazmat.primitives.asymmetric import mldsa


def new_key():
    return mldsa.MLDSA65PrivateKey.generate()


def sign_invoice(key, invoice: bytes) -> bytes:
    return key.sign(invoice)


def check_invoice(public_key, signature: bytes, invoice: bytes) -> None:
    public_key.verify(signature, invoice)


if __name__ == "__main__":
    k = new_key()
    s = sign_invoice(k, b"invoice 1001")
    check_invoice(k.public_key(), s, b"invoice 1001")
    print("invoice OK, signature bytes:", len(s))
