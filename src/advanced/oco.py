import time
from src.client import BinanceFuturesClient
from src.logger import setup_logger

log = setup_logger()

def futures_oco(symbol, side, quantity, tp_price, sl_price):
    client = BinanceFuturesClient().client

    tp = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="TAKE_PROFIT_MARKET",
        stopPrice=tp_price,
        quantity=quantity
    )

    sl = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="STOP_MARKET",
        stopPrice=sl_price,
        quantity=quantity
    )

    log.info("Logical OCO placed (TP + SL)")
    log.info(f"TP: {tp['orderId']} | SL: {sl['orderId']}")

    return tp, sl
