import sys
from src.client import BinanceFuturesClient
from src.validators import validate_common, validate_price
from src.logger import setup_logger

log = setup_logger()

def place_limit(symbol, side, quantity, price):
    client = BinanceFuturesClient().client
    validate_common(symbol, side, quantity)
    validate_price(price)

    log.info(f"Placing LIMIT {side} | {symbol} | qty={quantity} | price={price}")

    return client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )

if __name__ == "__main__":
    symbol, side, qty, price = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
    result = place_limit(symbol, side, qty, price)
    log.info(f"Order response: {result}")
