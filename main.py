from agents.market_agent import MarketAgent
from agents.prediction_agent import PredictionAgent

# Step 1: Market Data
market = MarketAgent()
candles = market.get_market_data("BTC-USD")

# Step 2: Prediction
predictor = PredictionAgent()
result = predictor.predict(candles)

print("\nFINAL PREDICTION")
print(result)