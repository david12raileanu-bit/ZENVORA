
COIN_NAME = "ZENVORA"
TICKER = "ZNV"

MAX_SUPPLY = 20_000_000
DECIMAL_PLACES = 8

UNITS_PER_COIN = 10 ** DECIMAL_PLACES
MAX_SUPPLY_UNITS = MAX_SUPPLY * UNITS_PER_COIN


def format_znv(amount):
    whole = amount // UNITS_PER_COIN
    fraction = amount % UNITS_PER_COIN
    return f"{whole:,}.{fraction:08d} {TICKER}"


print("==============================")
print("       WELCOME TO ZENVORA")
print("==============================")
print("Coin name:", COIN_NAME)
print("Ticker:", TICKER)
print("Maximum supply:", f"{MAX_SUPPLY:,}", TICKER)
print("Decimal places:", DECIMAL_PLACES)
print("Smallest unit:", format_znv(1))
print("Total smallest units:", f"{MAX_SUPPLY_UNITS:,}")
print("==============================")

# =================================
# ZENVORA WALLET SYSTEM (TEST)
# =================================

wallets = {
    "Alice": 100 * UNITS_PER_COIN,
    "Bob": 0
}


def show_balances():
    print("\n--- ZENVORA WALLET BALANCES ---")

    for name, balance in wallets.items():
        print(name + ":", format_znv(balance))

transactions = []
def transfer(sender, receiver, amount_units):

    if sender not in wallets or receiver not in wallets:
        print("ERROR: Wallet not found.")
        return

    if sender == receiver:
        print("ERROR: Cannot send to the same wallet.")
        return

    if not isinstance(amount_units, int) or amount_units <= 0:
        print("ERROR: Invalid amount.")
        return

    if wallets[sender] < amount_units:
        print("ERROR: Insufficient balance.")
        return

    wallets[sender] -= amount_units
    wallets[receiver] += amount_units
    transactions.append((sender, receiver, amount_units))
    print("\nSUCCESS: ZNV transferred!")

def show_transactions():
    print("\n--- ZENVORA TRANSACTION HISTORY ---")

    if not transactions:
        print("No transactions recorded.")
        return

    for number, (sender, receiver, amount) in enumerate(transactions, start=1):
        print(f"{number}. {sender} sent {format_znv(amount)} to {receiver}")#
print("\nWELCOME TO ZENVORA WALLETS")

show_balances()

transfer("Alice", "Bob", 25 * UNITS_PER_COIN)

show_balances()
show_transactions()
# ZENVORA BLOCKCHAIN (TEST)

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
        self.hash = self.calculate_hash()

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

test_block = Block(
    1,
    ["Alice sent 25 ZNV to Bob"],
    "0" * 64
)

print("\n--- ZENVORA BLOCK TEST ---")
print("Block number:", test_block.number)
print("Block hash:", test_block.hash)
print("Previous hash:", test_block.previous_hash)
# ZENVORA SECOND BLOCK TEST

second_block = Block(
    2,
    ["Bob sent 5 ZNV to Charlie"],
    test_block.hash
)

print("\n--- SECOND BLOCK TEST ---")
print("Block number:", second_block.number)
print("Previous block hash:", second_block.previous_hash)
print("New block hash:", second_block.hash)

def validate_block(block, previous_block=None):
    if block.calculate_hash() != block.hash:
        return False

    if previous_block is not None:
        if block.previous_hash != previous_block.hash:
            return False

    return True



print("\n--- ZENVORA BLOCKCHAIN VALIDATION ---")

print("Block 1 valid:", validate_block(test_block))
print("Block 2 valid:", validate_block(second_block, test_block))

# ZENVORA PROOF OF WORK MINING TEST

def mine_demo(data, difficulty=3):
    target = "0" * difficulty
    nonce = 0

    while True:
        candidate = f"{data}{nonce}".encode()
        block_hash = hashlib.sha256(candidate).hexdigest()

        if block_hash.startswith(target):
            return nonce, block_hash

        nonce += 1


print("\n--- ZENVORA MINING TEST ---")

nonce, mining_hash = mine_demo("ZENVORA BLOCK")
def mine_block(block, difficulty=3):
    nonce = 0
    target = "0" * difficulty

    while True:
        block.nonce = nonce
        block.hash = block.calculate_hash()

        if block.hash.startswith(target):
            return nonce, block.hash

        nonce += 1
print("Mining successful!")
print("Nonce:", nonce)
print("Mined hash:", mining_hash)

# ZENVORA BLOCK MINING




print("\n--- ZENVORA BLOCK MINING ---")

nonce, mined_hash = mine_block(second_block)

print("Block mined successfully!")
print("Block number:", second_block.number)
print("Nonce:", nonce)
print("Mined hash:", mined_hash)
print("Stored block hash:", second_block.hash)

print(
    "Block valid after mining:",
    validate_block(second_block, test_block)
# ZENVORA BLOCKCHAIN
)

class Blockchain:

    def __init__(self):
        self.chain = []

        genesis = Block(
            0,
            ["ZENVORA Genesis Block"],
            "0" * 64
        )

        mine_block(genesis)
        self.chain.append(genesis)

    def add_block(self, transactions):
        previous = self.chain[-1]

        new_block = Block(
            len(self.chain),
            transactions,
            previous.hash
        )

        mine_block(new_block)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(len(self.chain)):
            previous = None if i == 0 else self.chain[i - 1]

            if not validate_block(self.chain[i], previous):
                return False

        return True


# TEST THE ZENVORA BLOCKCHAIN

zenvora_chain = Blockchain()

zenvora_chain.add_block(["Alice sent 10 ZNV to Bob"])
zenvora_chain.add_block(["Bob sent 3 ZNV to Charlie"])
zenvora_chain.add_block(transactions)
print("\n--- ZENVORA BLOCKCHAIN TEST ---")
print("Total blocks:", len(zenvora_chain.chain))
print("Blockchain valid:", zenvora_chain.is_chain_valid())