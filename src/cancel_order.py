import sys
from src.client import BinanceFuturesClient
from src.logger import setup_logger

log = setup_logger()

def cancel_order(symbol, order_id):
    client = BinanceFuturesClient().client

    log.info(f"Cancelling order | {symbol} | orderId={order_id}")

    result = client.futures_cancel_order(
        symbol=symbol,
        orderId=order_id
    )

    log.info(f"Order cancelled | orderId={order_id}")
    print(f"Order cancelled | orderId={order_id}")

    return result


if __name__ == "__main__":
    symbol = sys.argv[1]
    order_id = int(sys.argv[2])
    cancel_order(symbol, order_id)
