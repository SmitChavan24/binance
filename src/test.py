
# from binance import Client, ThreadedWebsocketManager, ThreadedDepthCacheManager


# api_key = 'mKmVnWn97wePMN9BxzsPpKv2pJRa0h7QemLmfCrg5ZQXvFBXPkQAhs5m7JgLhUET'
# api_secret = 'JCnOf3NXHMYwukkCENjEl8TLztwaxtHSyX6OM23hicovQ2iBVGGeTLx4Hxgu44wD'


# # api_secret ="L216NsGWHEhl14hKE0t0U9rPn0FddKVXJ4DQ8Dy2OH70b6SPiBjTVuwaHV6Bqbky"
# # api_key ="ht3rZ5IFbQEb9cEFrE07eHYATDHU066MtGquMk118BInj978gEbXz4STWDCjw0L6"

# client = Client(api_key,api_secret)
# client.API_URL = "https://testnet.binancefuture.com"

# account = client.get_account()
# print(account)





######################################

import os
import sys
import logging
from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException

# ==========================
# Logging Configuration
# ==========================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

# ==========================
# Trading Bot Class
# ==========================
class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret,testnet=testnet)

        # Force Futures Testnet URL
        self.client.API_URL = "https://testnet.binancefuture.com"

        logging.info("Connected to Binance Futures Testnet")

    # --------------------------
    def validate_input(self, symbol, side, order_type, quantity, price=None):
        if side not in ["BUY", "SELL"]:
            raise ValueError("Side must be BUY or SELL")

        if order_type not in ["MARKET", "LIMIT"]:
            raise ValueError("Order type must be MARKET or LIMIT")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        if order_type == "LIMIT" and (price is None or price <= 0):
            raise ValueError("Limit orders require a valid price")

        return True

    # --------------------------
    def place_market_order(self, symbol, side, quantity):
        try:
            logging.info(f"Placing MARKET {side} order | {symbol} | Qty: {quantity}")

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logging.info(f"Order executed: {order}")
            return order

        except (BinanceAPIException, BinanceOrderException) as e:
            logging.error(f"Market order failed: {e}")
            return None

    # --------------------------
    def place_limit_order(self, symbol, side, quantity, price):
        try:
            logging.info(
                f"Placing LIMIT {side} order | {symbol} | Qty: {quantity} | Price: {price}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logging.info(f"Limit order placed: {order}")
            return order

        except (BinanceAPIException, BinanceOrderException) as e:
            logging.error(f"Limit order failed: {e}")
            return None

    # --------------------------
    def get_account_info(self):
        try:
            # account = self.client.futures_account()
            account = self.client.futures_account_balance()
            # balance = self.client.get_asset_details()
            print(account,"afsfs")
            logging.info("Fetched account information")
            return account
        except BinanceAPIException as e:
            logging.error(f"Account fetch failed: {e}")
            return None


# ==========================
# CLI Runner
# ==========================
def main():
    api_key = 'mKmVnWn97wePMN9BxzsPpKv2pJRa0h7QemLmfCrg5ZQXvFBXPkQAhs5m7JgLhUET'
    api_secret = 'JCnOf3NXHMYwukkCENjEl8TLztwaxtHSyX6OM23hicovQ2iBVGGeTLx4Hxgu44wD'

    if not api_key or not api_secret:
        print("❌ API keys not found in environment variables")
        return

    bot = BasicBot(api_key, api_secret)
    bot.get_account_info()

    # print("\n=== Binance Futures Testnet Bot ===")
    # symbol = input("Symbol (e.g. BTCUSDT): ").upper()
    # side = input("Side (BUY / SELL): ").upper()
    # order_type = input("Order Type (MARKET / LIMIT): ").upper()
    # quantity = float(input("Quantity: "))

    # price = None
    # if order_type == "LIMIT":
    #     price = float(input("Limit Price: "))

    # try:
    #     bot.validate_input(symbol, side, order_type, quantity, price)
    #     bot.get_account_info()
    #     if order_type == "MARKET":
    #         result = bot.place_market_order(symbol, side, quantity)
    #     else:
    #         result = bot.place_limit_order(symbol, side, quantity, price)

    #     if result:
    #         print("\n✅ Order Result:")
    #         print(result)
    #     else:
    #         print("\n❌ Order failed. Check logs.")

    # except Exception as e:
    #     logging.error(f"Input validation error: {e}")
    #     print(f"Error: {e}")


if __name__ == "__main__":
    main()
