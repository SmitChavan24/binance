import sys
from src.client import BinanceFuturesClient
from src.logger import setup_logger

log = setup_logger()

def stop_limit(symbol, side, quantity, stop_price, limit_price):
    client = BinanceFuturesClient().client

    log.info(
        f"STOP-LIMIT {side} | {symbol} | qty={quantity} | stop={stop_price} | limit={limit_price}"
    )

    return client.futures_create_order(
        symbol=symbol,
        side=side,
        type="STOP",
        quantity=quantity,
        stopPrice=stop_price,
        price=limit_price,
        timeInForce="GTC"
    )

if __name__ == "__main__":
    symbol, side, qty, stop_p, limit_p = (
        sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    )
    stop_limit(symbol, side, qty, stop_p, limit_p)
