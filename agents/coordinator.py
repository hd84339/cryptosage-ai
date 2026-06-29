import time
from utils.logger import logger
from agents.search_coordinator import SearchCoordinator
from agents.market_agent import MarketAgent
from agents.prediction_agent import PredictionAgent
from agents.risk_agent import RiskAgent
from agents.feedback_agent import FeedbackAgent

class CoordinatorAgent:
    def __init__(self):
        logger.info("Hermes Coordinator Agent initialized.")
        self.search_coordinator = SearchCoordinator()
        self.market_agent = MarketAgent()
        self.prediction_agent = PredictionAgent()
        self.risk_agent = RiskAgent()
        self.feedback_agent = FeedbackAgent()

    def run(self):
        workflow_start = time.time()
        logger.info("Starting Complete Crypto Research Workflow...")
        
        # 1. Search
        search_start = time.time()
        print("\n" + "="*50 + "\nSEARCH AGENT\n" + "="*50)
        logger.info("Initiating search for crypto prediction markets across platforms.")
        markets = self.search_coordinator.search_crypto_markets()
        search_time = time.time() - search_start
        
        # 2. Market Data
        market_start = time.time()
        print("\n" + "="*50 + "\nMARKET AGENT\n" + "="*50)
        logger.info("Retrieving historical candlestick data for the selected asset.")
        all_data = self.market_agent.get_market_data("BTC-USD")
        
        if len(all_data) < 2:
            logger.error("Not enough market data to run prediction and feedback.")
            return

        # Split data
        prediction_data = all_data[:-1]
        latest_candle = all_data[-1]
        previous_candle = all_data[-2]
        market_time = time.time() - market_start

        # 3. Prediction
        prediction_start = time.time()
        print("\n" + "="*50 + "\nPREDICTION AGENT\n" + "="*50)
        logger.info("Running Kronos Engine to predict future asset movement.")
        prediction_result = self.prediction_agent.predict(prediction_data)
        signal = prediction_result.get("signal", "UP")
        confidence = prediction_result.get("confidence", 0.5)
        prediction_time = time.time() - prediction_start

        # 4. Risk
        risk_start = time.time()
        print("\n" + "="*50 + "\nRISK AGENT\n" + "="*50)
        logger.info("Calculating optimal position size based on prediction confidence.")
        risk_result = self.risk_agent.kelly_position_size(confidence)
        risk_time = time.time() - risk_start

        # 5. Feedback
        feedback_start = time.time()
        print("\n" + "="*50 + "\nFEEDBACK AGENT\n" + "="*50)
        logger.info("Verifying prediction accuracy against the latest actual market data.")
        last_close = previous_candle["close"]
        current_close = latest_candle["close"]
        
        feedback_result = self.feedback_agent.evaluate(signal, confidence, last_close, current_close)
        feedback_time = time.time() - feedback_start
        
        logger.success("Workflow orchestration completed successfully.")
        
        workflow_time = time.time() - workflow_start
        
        # Final Report
        print("\n" + "="*50)
        print("FINAL AI CRYPTO REPORT")
        print("======================")
        print()
        print(f"Prediction Markets Found : {len(markets)}")
        print()
        print(f"Selected Asset           : BTC-USD")
        print()
        print(f"Prediction               : {signal}")
        print()
        print(f"Confidence               : {int(confidence * 100)}%")
        print()
        print(f"Kelly Position Size      : {int(risk_result.get('kelly_fraction', 0) * 100)}%")
        print()
        print(f"Feedback Result          : {'Correct' if feedback_result.get('correct') else 'Incorrect'}")
        print()
        print(f"Previous Close           : {last_close}")
        print()
        print(f"Current Close            : {current_close}")
        print()
        print(f"Workflow Status          : SUCCESS")
        print()
        print(f"Search Time              : {search_time:.2f} seconds")
        print(f"Market Data Time         : {market_time:.2f} seconds")
        print(f"Prediction Time          : {prediction_time:.2f} seconds")
        print(f"Risk Time                : {risk_time:.2f} seconds")
        print(f"Feedback Time            : {feedback_time:.2f} seconds")
        print()
        print(f"Total Workflow Time      : {workflow_time:.2f} seconds")
        print("="*50 + "\n")