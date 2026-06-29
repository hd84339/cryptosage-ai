import concurrent.futures
from agents.search_agent import SearchAgent
from agents.kalshi_search_agent import KalshiSearchAgent
from utils.logger import logger

class SearchCoordinator:
    def __init__(self):
        self.polymarket_agent = SearchAgent()
        self.kalshi_agent = KalshiSearchAgent()
        logger.info("Search Coordinator initialized.")

    def search_crypto_markets(self):
        logger.info("Starting combined parallel search (Polymarket + Kalshi)...")
        
        poly_markets = []
        kalshi_markets = []
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
            future_poly = executor.submit(self.polymarket_agent.find_crypto_markets)
            future_kalshi = executor.submit(self.kalshi_agent.search_crypto_markets)
            
            poly_markets = future_poly.result()
            kalshi_markets = future_kalshi.result()
            
        combined = poly_markets + kalshi_markets
        
        # Deduplicate by title
        seen_titles = set()
        deduped_markets = []
        for m in combined:
            title = (m.get("question") or m.get("title") or m.get("ticker") or "").lower().strip()
            if title and title not in seen_titles:
                seen_titles.add(title)
                deduped_markets.append(m)
                
        if len(deduped_markets) == 0:
            logger.warning("No crypto prediction markets found.\nSwitching to default monitored asset BTC-USD.")
        else:
            logger.success(f"Combined Search: Found {len(deduped_markets)} final unique crypto markets.")
            
        return deduped_markets
