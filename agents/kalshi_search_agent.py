from utils.logger import logger
from tools.kalshi_tool import KalshiTool
from tools.openrouter_client import client


class KalshiSearchAgent:
    def __init__(self):
        self.kalshi = KalshiTool()
        logger.info("Kalshi Search Agent initialized.")

    def is_crypto_related(self, market_text: str) -> bool:
        try:
            response = client.chat.completions.create(
                model="deepseek/deepseek-chat-v3-0324",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a crypto market classifier. "
                            "Respond ONLY with YES or NO."
                        )
                    },
                    {
                        "role": "user",
                        "content": f"""
Determine whether this Kalshi market is related to
Bitcoin, Ethereum, or cryptocurrency.

Market:
{market_text}
"""
                    }
                ],
                temperature=0
            )

            answer = response.choices[0].message.content.strip().upper()
            return "YES" in answer

        except Exception as e:
            logger.error(f"LLM classification failed: {e}")
            return False

    def search_crypto_markets(self):
        logger.info("Searching Kalshi...")

        markets = self.kalshi.get_active_markets()
        logger.info(f"Markets Retrieved: {len(markets)}")

        crypto = []
        keywords = ["bitcoin", "btc", "ethereum", "eth", "crypto", "solana", "sol", "dogecoin", "doge", "xrp"]

        keyword_matches = 0
        llm_verifications = 0
        final_crypto = 0

        for market in markets:
            title = (
                market.get("title")
                or market.get("ticker")
                or ""
            )

            # Fast local pre-filter
            if not any(kw in title.lower() for kw in keywords):
                continue
                
            keyword_matches += 1
            llm_verifications += 1

            if self.is_crypto_related(title):
                crypto.append(market)
                final_crypto += 1

        logger.info(f"Keyword Matches: {keyword_matches}")
        logger.info(f"LLM Verification: {llm_verifications} markets")
        logger.success(f"Final Crypto Markets: {final_crypto}")

        return crypto