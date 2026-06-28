from utils.logger import logger


class RiskAgent:
    def __init__(self):
        logger.info("Risk Agent initialized.")

    def kelly_position_size(self, confidence, signal_strength=1.0):
        """
        Kelly Criterion simplified for trading allocation
        """

        p = confidence
        q = 1 - confidence

        # assume even odds (simplified crypto assumption)
        b = 1

        kelly_fraction = (b * p - q) / b

        # safety clamp (never go full Kelly in real systems)
        kelly_fraction = max(0, min(kelly_fraction, 0.25))

        position_size = kelly_fraction * signal_strength

        logger.success(f"Kelly fraction: {kelly_fraction:.4f}")

        return {
            "kelly_fraction": kelly_fraction,
            "position_size": position_size
        }
    