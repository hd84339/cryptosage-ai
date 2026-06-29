import numpy as np
from utils.logger import logger


class KronosEngine:
    def __init__(self):
        logger.info("Kronos Engine initialized (lightweight mode).")

    def predict(self, features):
        """
        Simulated Kronos-style prediction engine
        (replaceable with real model later)
        """

        if len(features) < 10:
            return {"signal": "NEUTRAL", "confidence": 0.0}

        # Take last window of features
        window = features[-20:]

        # Simple weighted scoring (proxy for ML model)
        score = np.mean(window[:, 0]) + np.mean(window[:, 2]) * 0.5

        if score > 0:
            signal = "UP"
        else:
            signal = "DOWN"

        # Normalize a very large score to a [0, 1] range deterministically
        normalized_score = min(1.0, (abs(score) % 1000) / 1000.0)
        confidence = 0.55 + (0.35 * normalized_score)

        logger.success(f"Kronos prediction: {signal} | confidence: {confidence:.4f}")

        return {
            "signal": signal,
            "confidence": float(confidence)
        }