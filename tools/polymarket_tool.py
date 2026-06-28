import requests
from utils.logger import logger

BASE_URL = "https://gamma-api.polymarket.com"


class PolymarketTool:
    def __init__(self):
        logger.info("Polymarket Tool initialized.")

    def get_active_markets(self, limit: int = 20) -> list:
        """
        Fetch active markets from Polymarket.
        """
        try:
            response = requests.get(
                f"{BASE_URL}/markets",
                params={
                    "active": "true",
                    "closed": "false",
                    "limit": limit,
                },
                timeout=30,
                headers={
                    "User-Agent": "CryptoSageAI/1.0"
                }
            )
            
            response.raise_for_status()
            markets = response.json()
            
            logger.success(f"Fetched {len(markets)} active markets.")
            return markets

        except Exception as e:
            logger.error(f"Polymarket Error: {e}")
            return []