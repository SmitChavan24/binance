import sys
from src.client import BinanceFuturesClient
from src.validators import validate_common
from src.logger import setup_logger

log = setup_logger()

def place_market(symbol, side, quantity):
    client = BinanceFuturesClient().client
    validate_common(symbol, side, quantity)

    log.info(f"Placing MARKET {side} | {symbol} | qty={quantity}")

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )

    order_id = order.get("orderId")

    log.info(f"Market order placed | orderId={order_id}")
    print(f"Order ID: {order_id}")

    return order_id


if __name__ == "__main__":
    symbol, side, qty = sys.argv[1], sys.argv[2], float(sys.argv[3])
    result = place_market(symbol, side, qty)
    log.info(f"Order response: {result}")
