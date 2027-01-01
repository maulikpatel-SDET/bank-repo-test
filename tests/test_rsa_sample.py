"""Test code only. The help says test-folder code is not ranked in Priorities."""
from cryptography.hazmat.primitives.asymmetric import rsa


def test_key_size():
    assert rsa.generate_private_key(public_exponent=65537, key_size=2048).key_size == 2048






# testing PR
# PR