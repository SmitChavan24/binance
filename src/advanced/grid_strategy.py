from src.client import BinanceFuturesClient
from src.logger import setup_logger

log = setup_logger()

def grid(symbol, lower, upper, grids, quantity):
    client = BinanceFuturesClient().client
    step = (upper - lower) / grids

    log.info(f"Grid strategy started | {symbol}")

    for i in range(grids):
        buy_price = lower + (i * step)
        sell_price = buy_price + step

        client.futures_create_order(
            symbol=symbol,
            side="BUY",
            type="LIMIT",
            quantity=quantity,
            price=round(buy_price, 2),
            timeInForce="GTC"
        )

        client.futures_create_order(
            symbol=symbol,
            side="SELL",
            type="LIMIT",
            quantity=quantity,
            price=round(sell_price, 2),
            timeInForce="GTC"
        )

        log.info(f"Grid level {i+1} placed")
