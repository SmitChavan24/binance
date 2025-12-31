import sys
from src.client import BinanceFuturesClient
from src.validators import validate_common, validate_price
from src.logger import setup_logger

log = setup_logger()

def place_limit(symbol, side, quantity, price):
    """
    Place a LIMIT order on Binance Futures
    
    Args:
        symbol: Trading pair (e.g., 'BTCUSDT')
        side: 'BUY' or 'SELL'
        quantity: Order quantity
        price: Limit price
        
    Returns:
        dict: Order response from Binance API
        
    Raises:
        BinanceAPIException: If the API request fails
        ValueError: If validation fails
    """
    client = BinanceFuturesClient().client
    validate_common(symbol, side, quantity)
    validate_price(price)

    log.info(f"Placing LIMIT {side} | {symbol} | qty={quantity} | price={price}")

    try:
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        log.info(f"Order placed successfully - OrderID: {response.get('orderId')}")
        return response
    except Exception as e:
        log.error(f"Failed to place order: {str(e)}")
        raise

if __name__ == "__main__":
    if len(sys.argv) != 5:
        log.error("Usage: python script.py <symbol> <side> <quantity> <price>")
        log.error("Example: python script.py BTCUSDT BUY 0.001 50000.0")
        sys.exit(1)
    
    try:
        symbol = sys.argv[1]
        side = sys.argv[2]
        qty = float(sys.argv[3])
        price = float(sys.argv[4])
        
        result = place_limit(symbol, side, qty, price)
        log.info(f"Order response: {result}")
        
    except ValueError as e:
        log.error(f"Invalid input: {e}")
        sys.exit(1)
    except Exception as e:
        log.error(f"Error: {e}")
        sys.exit(1)