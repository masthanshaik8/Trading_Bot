from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        self.base_url = os.getenv("BASE_URL")

        self.client = Client(self.api_key, self.api_secret)
        self.client.FUTURES_URL = self.base_url

    def get_client(self):
        return self.client