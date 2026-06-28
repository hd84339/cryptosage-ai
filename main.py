from agents.market_agent import MarketAgent
from agents.prediction_agent import PredictionAgent
from agents.risk_agent import RiskAgent

# Market data
market = MarketAgent()
candles = market.get_market_data("BTC-USD")

# Prediction
predictor = PredictionAgent()
prediction = predictor.predict(candles)

# Risk
risk = RiskAgent()
allocation = risk.kelly_position_size(prediction["confidence"])

print("\nFINAL SYSTEM OUTPUT")
print({
    "prediction": prediction,
    "risk": allocation
})