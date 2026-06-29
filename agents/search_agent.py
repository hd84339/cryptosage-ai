from utils.logger import logger
from tools.polymarket_tool import PolymarketTool
from tools.openrouter_client import client

class SearchAgent:
    def __init__(self):
        self.polymarket = PolymarketTool()
        logger.info("Search Agent initialized.")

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
Classify if this prediction market is related to Bitcoin or Ethereum crypto ecosystem.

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

    def find_crypto_markets(self):
        logger.info("Searching Polymarket...")

        markets = self.polymarket.get_active_markets()
        logger.info(f"Markets Retrieved: {len(markets)}")

        filtered = []
        keywords = ["bitcoin", "btc", "ethereum", "eth", "crypto", "solana", "sol", "dogecoin", "doge", "xrp"]

        keyword_matches = 0
        llm_verifications = 0
        final_crypto = 0

        for market in markets:
            title = market.get("question", "")
            
            # Fast local pre-filter
            if not any(kw in title.lower() for kw in keywords):
                continue
                
            keyword_matches += 1
            llm_verifications += 1

            if self.is_crypto_related(title):
                filtered.append(market)
                final_crypto += 1

        logger.info(f"Keyword Matches: {keyword_matches}")
        logger.info(f"LLM Verification: {llm_verifications} markets")
        logger.success(f"Final Crypto Markets: {final_crypto}")

        return filtered