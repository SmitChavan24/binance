import time
from src.client import BinanceFuturesClient
from src.logger import setup_logger

log = setup_logger()

def get_quantity_precision(client, symbol):
    """Get the quantity precision for a symbol"""
    exchange_info = client.futures_exchange_info()
    for s in exchange_info['symbols']:
        if s['symbol'] == symbol:
            # Find the LOT_SIZE filter
            for f in s['filters']:
                if f['filterType'] == 'LOT_SIZE':
                    step_size = f['stepSize']
                    # Count decimal places in step_size
                    precision = len(step_size.rstrip('0').split('.')[1]) if '.' in step_size else 0
                    return precision
    return 3  # default fallback

def twap(symbol, side, total_qty, slices, interval):
    client = BinanceFuturesClient().client
    
    # Get correct precision for this symbol
    precision = get_quantity_precision(client, symbol)
    
    slice_qty = total_qty / slices

    log.info(f"TWAP started | {symbol} | total={total_qty} | slices={slices} | precision={precision}")

    for i in range(slices):
        client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=round(slice_qty, precision)
        )
        log.info(f"TWAP slice {i+1}/{slices} executed")
        if i < slices - 1:  # Don't sleep after last slice
            time.sleep(interval)