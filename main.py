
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