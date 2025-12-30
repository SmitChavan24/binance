import sys
from src.client import BinanceFuturesClient
from src.logger import setup_logger

log = setup_logger()

def cancel_all_orders(symbol):
    client = BinanceFuturesClient().client

    log.info(f"Cancelling ALL open orders | {symbol}")

    result = client.futures_cancel_all_open_orders(
        symbol=symbol
    )

    log.info(f"All open orders cancelled | {symbol}")
    print(f"All open orders cancelled for {symbol}")

    return result


if __name__ == "__main__":
    symbol = sys.argv[1]
    cancel_all_orders(symbol)
