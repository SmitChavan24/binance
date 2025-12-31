import sys
import time
from src.client import BinanceFuturesClient
from src.validators import validate_common, validate_price
from src.logger import setup_logger

log = setup_logger()


# ---------------------------------------------------------------------------
# HELPERS
# ---------------------------------------------------------------------------

def wait_for_position(client, symbol, timeout=15):
    """
    Wait until a Futures position is actually open.
    Returns positionAmt (+LONG / -SHORT)
    """
    start = time.time()

    while time.time() - start < timeout:
        positions = client.futures_position_information(symbol=symbol)

        for p in positions:
            amt = float(p["positionAmt"])
            if abs(amt) > 0:
                return amt

        time.sleep(0.25)

    raise TimeoutError("Position not opened within timeout")


def exit_side_from_position(position_amt):
    """
    Determines exit side from net position
    """
    return "SELL" if position_amt > 0 else "BUY"


# ---------------------------------------------------------------------------
# MAIN ORCHESTRATOR
# ---------------------------------------------------------------------------

def futures_oco(
    symbol,
    entry_side,
    quantity,
    take_profit_price,
    stop_loss_price,
    entry_type="MARKET",
    entry_price=None
):
    client = BinanceFuturesClient().client

    validate_common(symbol, entry_side, quantity)
    validate_price(take_profit_price)
    validate_price(stop_loss_price)

    log.info(f"Opening Futures position | {entry_side} {quantity} {symbol}")

    # -----------------------------------------------------------------------
    # 1️⃣ ENTRY ORDER
    # -----------------------------------------------------------------------
    entry_params = {
        "symbol": symbol,
        "side": entry_side,
        "type": entry_type,
        "quantity": quantity
    }

    if entry_type == "LIMIT":
        if entry_price is None:
            raise ValueError("LIMIT entry requires entry_price")

        entry_params.update({
            "price": entry_price,
            "timeInForce": "GTC"
        })

    entry_order = client.futures_create_order(**entry_params)
    log.info("Entry order placed")

    # -----------------------------------------------------------------------
    # 2️⃣ WAIT FOR POSITION OPEN
    # -----------------------------------------------------------------------
    position_amt = wait_for_position(client, symbol)
    exit_side = exit_side_from_position(position_amt)

    log.info(f"Position opened | Size: {position_amt}")

    # -----------------------------------------------------------------------
    # 3️⃣ TAKE PROFIT
    # -----------------------------------------------------------------------
    tp_order = client.futures_create_order(
        symbol=symbol,
        side=exit_side,
        type="TAKE_PROFIT_MARKET",
        stopPrice=take_profit_price,
        closePosition=True,
        workingType="MARK_PRICE"
    )

    log.info("Take profit order placed")

    # -----------------------------------------------------------------------
    # 4️⃣ STOP LOSS
    # -----------------------------------------------------------------------
    sl_order = client.futures_create_order(
        symbol=symbol,
        side=exit_side,
        type="STOP_MARKET",
        stopPrice=stop_loss_price,
        closePosition=True,
        workingType="MARK_PRICE"
    )

    log.info("Stop loss order placed")

    return {
        "entry": entry_order,
        "take_profit": tp_order,
        "stop_loss": sl_order
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    if len(sys.argv) != 6:
        print("Usage:")
        print("  python oco.py <symbol> <entry_side> <quantity> <take_profit> <stop_loss>")
        print("")
        print("Examples:")
        print("  LONG:")
        print("    python oco.py BTCUSDT BUY 0.02 88900 88800")
        print("")
        print("  SHORT:")
        print("    python oco.py BTCUSDT SELL 0.02 88500 89000")
        sys.exit(1)

    try:
        symbol = sys.argv[1]
        entry_side = sys.argv[2].upper()
        quantity = float(sys.argv[3])
        take_profit = float(sys.argv[4])
        stop_loss = float(sys.argv[5])

        result = futures_oco(
            symbol=symbol,
            entry_side=entry_side,
            quantity=quantity,
            take_profit_price=take_profit,
            stop_loss_price=stop_loss
        )

        print("\n" + "=" * 60)
        print("ORDERS PLACED:")
        print(f"Entry Order: {result['entry'].get('orderId', 'N/A')}")
        print("Take Profit: placed")
        print("Stop Loss:   placed")
        print("=" * 60)
        print("\nNOTE:")
        print("TP & SL are independent Futures orders.")
        print("When one fills, the other must be cancelled (or use WebSocket).")

    except Exception as e:
        log.error(f"Execution failed: {e}")
        sys.exit(1)
