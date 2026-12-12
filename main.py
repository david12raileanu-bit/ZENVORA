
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
