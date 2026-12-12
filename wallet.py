
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey
)
from cryptography.hazmat.primitives import serialization


class Wallet:

    def __init__(self):
        # Generate a new private key
        self.private_key = Ed25519PrivateKey.generate()

        # Derive the public key
        self.public_key = self.private_key.public_key()

    def get_public_key(self):
        return self.public_key.public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw
        ).hex()

    def sign_transaction(self, transaction_data):
        return self.private_key.sign(
            transaction_data.encode("utf-8")
        )

    @staticmethod
    def verify_signature(public_key_hex, transaction_data, signature):
        try:
            public_key_bytes = bytes.fromhex(public_key_hex)

            public_key = Ed25519PublicKey.from_public_bytes(
                public_key_bytes
            )

            public_key.verify(
                signature,
                transaction_data.encode("utf-8")
            )

            return True

        except Exception:
            return False


# ZENVORA WALLET SECURITY TEST
alice = Wallet()

transaction = "Alice sends 10 ZNV to Bob"

signature = alice.sign_transaction(transaction)

valid = Wallet.verify_signature(
    alice.get_public_key(),
    transaction,
    signature
)

print("--- ZENVORA WALLET TEST ---")
print("Public key:", alice.get_public_key())
print("Signature valid:", valid)
