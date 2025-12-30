import os
from binance import Client
from src.logger import setup_logger

log = setup_logger()

class BinanceFuturesClient:
    def __init__(self, testnet=True):
        self.api_key = 'mKmVnWn97wePMN9BxzsPpKv2pJRa0h7QemLmfCrg5ZQXvFBXPkQAhs5m7JgLhUET'
        self.api_secret = 'JCnOf3NXHMYwukkCENjEl8TLztwaxtHSyX6OM23hicovQ2iBVGGeTLx4Hxgu44wD'

        if not self.api_key or not self.api_secret:
            raise RuntimeError("API keys not set in environment variables")

        self.client = Client(self.api_key, self.api_secret, testnet=testnet)

        # Futures Testnet URL
        if testnet:
            self.client.API_URL = "https://testnet.binancefuture.com"

        log.info("Connected to Binance USDT-M Futures")
