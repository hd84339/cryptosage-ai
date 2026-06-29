import requests
from utils.logger import logger


class KalshiTool:
    BASE_URL = "https://external-api.kalshi.com/trade-api/v2"

    def __init__(self):
        logger.info("Kalshi Tool initialized.")

    def get_active_markets(self, limit=100):
        """
        Fetch active Kalshi markets.
        """

        try:
            url = f"{self.BASE_URL}/markets"

            params = {
                "status": "open",
                "limit": limit
            }

            response = requests.get(url, params=params, timeout=20)
            response.raise_for_status()

            data = response.json()

            markets = data.get("markets", [])

            logger.success(f"Fetched {len(markets)} Kalshi markets.")

            return markets

        except Exception as e:
            logger.error(f"Kalshi fetch failed: {e}")
            return []