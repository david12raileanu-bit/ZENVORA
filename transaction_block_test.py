import hashlib
import json
import time

# A simple ZENVORA transaction
transaction = {
    "sender": "Alice",
    "receiver": "Bob",
    "amount": 10
}

class Block:
    def __init__(self, number, transactions, previous_hash):
        self.number = number
        self.transactions = transactions
        self.timestamp = time.time()
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_data = json.dumps({
            "number": self.number,
            "transactions": self.transactions,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash
        }, sort_keys=True)

        return hashlib.sha256(block_data.encode()).hexdigest()


# Create the first transaction block
genesis_hash = "0" * 64

block = Block(
    1,
    [transaction],
    genesis_hash
)

print("--- ZENVORA TRANSACTION BLOCK TEST ---")
print("Block number:", block.number)
print("Transaction:", block.transactions)
print("Previous hash:", block.previous_hash)
print("Block hash:", block.hash)