
import hashlib
import json
import time


class Block:
    def __init__(self, number, transactions, previous_hash):
        self.number = number
        self.transactions = transactions
        self.timestamp = time.time()
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = ""

    def calculate_hash(self):
        block_data = json.dumps({
            "number": self.number,
            "transactions": self.transactions,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True)

        return hashlib.sha256(
            block_data.encode()
        ).hexdigest()


def mine_block(block, difficulty):
    target = "0" * difficulty
    attempts = 0

    while True:
        block.hash = block.calculate_hash()
        attempts += 1

        if block.hash.startswith(target):
            return attempts

        block.nonce += 1


# Create a ZENVORA test block
block = Block(
    1,
    [{"sender": "Alice", "receiver": "Bob", "amount": 10}],
    "0" * 64
)

print("--- ZENVORA PROOF OF WORK ---")

difficulty = 3
attempts = mine_block(block, difficulty)

print("Block mined successfully!")
print("Block number:", block.number)
print("Difficulty:", difficulty)
print("Nonce:", block.nonce)
print("Attempts:", attempts)
print("Block hash:", block.hash)
print("Valid proof:", block.hash.startswith("0" * difficulty))
