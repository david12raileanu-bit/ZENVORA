import hashlib

class Wallet:
    def __init__(self, name):
        self.name = name
        self.balance = 100

    def send(self, receiver, amount):
        if amount <= 0 or amount > self.balance:
            return False

        self.balance -= amount
        receiver.balance += amount
        return True


alice = Wallet("Alice")
bob = Wallet("Bob")

print("--- ZENVORA WALLET TEST ---")

success = alice.send(bob, 10)

print("Transfer successful:", success)
print("Alice balance:", alice.balance, "ZNV")
print("Bob balance:", bob.balance, "ZNV")