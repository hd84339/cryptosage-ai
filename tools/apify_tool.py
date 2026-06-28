import requests
from utils.logger import logger


class ApifyTool:
    def __init__(self):
        logger.info("Market Data Tool initialized (Binance fallback).")

    def fetch_crypto_history(self, symbol="BTCUSDT", limit=1000):
        """
        Fetch OHLCV data from Binance public API (no API key needed)
        """

        try:
            url = "https://api.binance.com/api/v3/klines"

            params = {
                "symbol": symbol,
                "interval": "1m",
                "limit": limit
            }

            response = requests.get(url, params=params, timeout=20)
            response.raise_for_status()

            data = response.json()

            # Convert raw Binance format into clean structure
            candles = []

            for d in data:
                candles.append({
                    "open_time": d[0],
                    "open": float(d[1]),
                    "high": float(d[2]),
                    "low": float(d[3]),
                    "close": float(d[4]),
                    "volume": float(d[5]),
                })

            logger.success(f"Fetched {len(candles)} BTC candles from Binance")

            return candles

        except Exception as e:
            logger.error(f"Market data fetch failed: {e}")
            return []