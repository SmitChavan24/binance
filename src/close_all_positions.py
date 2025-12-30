from src.client import BinanceFuturesClient
from src.logger import setup_logger

log = setup_logger()

def close_all_positions():
    client = BinanceFuturesClient().client
    positions = client.futures_position_information()

    for pos in positions:
        qty = float(pos["positionAmt"])
        symbol = pos["symbol"]

        if qty == 0:
            continue

        side = "SELL" if qty > 0 else "BUY"

        log.info(f"Closing position | {symbol} | qty={abs(qty)}")

        client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=abs(qty),
            reduceOnly=True
        )

    print("All open positions closed")
