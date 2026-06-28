from utils.logger import logger
from tools.polymarket_tool import PolymarketTool
from tools.openrouter_client import client
import json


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
                            "Respond ONLY in JSON format like this: "
                            "{ \"crypto\": true } or { \"crypto\": false }"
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

            choice = response.choices[0]
            content = None

            if hasattr(choice, "message"):
                content = getattr(choice.message, "content", None)
                if content is None and isinstance(choice.message, dict):
                    content = choice.message.get("content")

            if content is None:
                content = str(choice)

            content = content.strip()
            if content.startswith("```") and content.endswith("```"):
                content = content[3:-3].strip()
                if content.startswith("json"):
                    content = content[4:].strip()

            if not content:
                logger.error("LLM classification failed: empty response content")
                return False

            def parse_json(text: str):
                text = text.strip()
                try:
                    return json.loads(text)
                except json.JSONDecodeError:
                    start = text.find("{")
                    end = text.rfind("}")
                    if start != -1 and end != -1 and end > start:
                        try:
                            return json.loads(text[start:end + 1])
                        except json.JSONDecodeError:
                            return None
                    return None

            result = parse_json(content)
            if result is None:
                logger.error(f"LLM JSON parse failed. Response content: {content!r}")
                return False

            return result.get("crypto", False)

        except Exception as e:
            logger.error(f"LLM classification failed: {e}")
            return False

    def find_crypto_markets(self):
        logger.info("Searching Polymarket using AI...")

        markets = self.polymarket.get_active_markets()

        filtered = []

        for market in markets:
            title = market.get("question", "")

            if self.is_crypto_related(title):
                filtered.append(market)

        logger.success(f"AI found {len(filtered)} crypto markets.")

        return filtered