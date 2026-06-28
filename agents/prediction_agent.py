from utils.logger import logger
from utils.features import build_features
from models.kronos_engine import KronosEngine


class PredictionAgent:
    def __init__(self):
        self.model = KronosEngine()
        logger.info("Prediction Agent initialized.")

    def predict(self, candles):
        logger.info("Building features for Kronos model...")

        features = build_features(candles)

        logger.info(f"Feature shape: {features.shape}")

        result = self.model.predict(features)

        return result