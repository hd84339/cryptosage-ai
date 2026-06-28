from utils.logger import logger
from tools.apify_tool import ApifyTool


class MarketAgent:
    def __init__(self):
        self.apify = ApifyTool()
        logger.info("Market Agent initialized.")

    def get_market_data(self, symbol="BTC-USD"):
        logger.info(f"Fetching market data for {symbol}...")

        data = self.apify.fetch_crypto_history(symbol=symbol.replace("-USD", "USDT"))

        # Basic validation
        if not data:
            logger.error("No market data received")
            return []

        logger.success(f"Market data ready: {len(data)} records")

        return data