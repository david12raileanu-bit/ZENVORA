
# ZENVORA WALLET TRANSFER TEST

UNITS_PER_COIN = 100_000_000


def format_znv(amount):
    whole = amount // UNITS_PER_COIN
    fraction = amount % UNITS_PER_COIN
    return f"{whole:,}.{fraction:08d} ZNV"


class Wallet:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def send(self, receiver, amount):
        if type(amount) is not int or amount <= 0:
            print("ERROR: Invalid amount.")
            return False

        if amount > self.balance:
            print("ERROR: Insufficient balance.")
            return False

        if receiver is self:
            print("ERROR: Cannot send to yourself.")
            return False

        self.balance -= amount
        receiver.balance += amount

        print("\nTransfer successful!")
        return True


# Create two wallets
miner = Wallet("ZENVORA Miner", 120 * UNITS_PER_COIN)
alice = Wallet("Alice", 0)

print("--- BEFORE TRANSFER ---")
print("Miner:", format_znv(miner.balance))
print("Alice:", format_znv(alice.balance))

# Miner sends Alice 25 ZNV
miner.send(alice, 25 * UNITS_PER_COIN)

print("\n--- AFTER TRANSFER ---")
print("Miner:", format_znv(miner.balance))
print("Alice:", format_znv(alice.balance))

print("\n--- ZENVORA TRANSFER SUMMARY ---")
print("Total balances:", format_znv(
    miner.balance + alice.balance
))
