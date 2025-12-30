import time
from src.client import BinanceFuturesClient
from src.logger import setup_logger

log = setup_logger()

def twap(symbol, side, total_qty, slices, interval):
    client = BinanceFuturesClient().client
    slice_qty = total_qty / slices

    log.info(f"TWAP started | {symbol} | total={total_qty} | slices={slices}")

    for i in range(slices):
        client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=round(slice_qty, 6)
        )
        log.info(f"TWAP slice {i+1}/{slices} executed")
        time.sleep(interval)
