def validate_common(symbol, side, quantity):
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Invalid symbol")

    if side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")


def validate_price(price):
    if price is None or price <= 0:
        raise ValueError("Invalid price")
