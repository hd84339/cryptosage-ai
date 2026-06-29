# Crypto Prediction Multi-Agent System

## Project Overview
This project is an AI-powered crypto research and trading prediction system built using a multi-agent architecture. The system utilizes specialized agents to search markets, fetch historical data, run predictive models (Kronos Engine), perform risk management calculations (Kelly Criterion) for position sizing, and close the loop with a real market feedback mechanism to store performance data.

## Architecture Diagram
```mermaid
graph TD;
    Hermes[Hermes Coordinator] --> SearchCoord[Search Coordinator];
    SearchCoord --> Poly[Polymarket Agent];
    SearchCoord --> Kalshi[Kalshi Agent];
    Poly --> Combined[Combined Markets];
    Kalshi --> Combined;
    Combined --> Market[Market Agent];
    Market --> Prediction[Prediction Agent];
    Prediction --> Risk[Risk Agent];
    Risk --> Feedback[Feedback Agent];
    Feedback --> Store[Performance Store];
```

## Installation

1. Navigate to the project directory:
   ```bash
   cd cryptosage-ai
   ```
2. Create and activate a Python virtual environment (recommended):
   ```bash
   python -m venv .venv
   
   # On Windows:
   .\.venv\Scripts\activate
   
   # On macOS/Linux:
   source .venv/bin/activate
   ```
3. Install the required dependencies from `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables in a `.env` file (if required for APIs like Binance, Polymarket, or OpenAI).

## How to run

To start the crypto prediction workflow, run the main script from the root of the project:
```bash
python main.py
```

## Sample output

```
2026-06-28 22:45:28 | INFO | Market Data Tool initialized (Binance fallback).
2026-06-28 22:45:28 | INFO | Market Agent initialized.
2026-06-28 22:45:28 | INFO | Fetching market data for BTC-USD...
2026-06-28 22:45:40 | INFO | Kronos Engine initialized (lightweight mode).
2026-06-28 22:45:40 | INFO | Prediction Agent initialized.
2026-06-28 22:45:40 | INFO | Building features for Kronos model...
2026-06-28 22:45:40 | INFO | Feature shape: (1000, 3)
2026-06-28 22:45:40 | SUCCESS | Kronos prediction: UP | confidence: 0.6543
2026-06-28 22:45:40 | INFO | Risk Agent initialized.
2026-06-28 22:45:40 | SUCCESS | Kelly fraction: 0.2500

FINAL SYSTEM OUTPUT
{'prediction': {'signal': 'UP', 'confidence': 0.6543}, 'risk': {'kelly_fraction': 0.25, 'position_size': 0.25}}
```