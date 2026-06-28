import numpy as np


def build_features(candles):
    """
    Convert raw OHLCV candles into ML-ready features
    """

    closes = np.array([c["close"] for c in candles])
    highs = np.array([c["high"] for c in candles])
    lows = np.array([c["low"] for c in candles])

    # Returns
    returns = np.diff(closes, prepend=closes[0])

    # Volatility (simple rolling approximation)
    volatility = highs - lows

    # Momentum (trend strength)
    momentum = closes - np.roll(closes, 5)
    momentum[:5] = 0

    features = np.column_stack([
        returns,
        volatility,
        momentum
    ])

    return features