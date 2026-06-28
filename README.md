# Crypto Prediction Multi-Agent System

## Project Overview
This project is an AI-powered crypto research and trading prediction system built using a multi-agent architecture. The system utilizes specialized agents to fetch market data, analyze trends, run predictive models (Kronos Engine), and perform risk management calculations (Kelly Criterion) for position sizing.

## Architecture Diagram
```mermaid
graph TD;
    Coordinator[Coordinator Agent] --> Market[Market Agent];
    Coordinator --> Prediction[Prediction Agent];
    Coordinator --> Risk[Risk Agent];
    Coordinator --> Search[Search Agent];
    Market --> |Candlestick Data| Prediction;
    Prediction --> |Trading Signal & Confidence| Risk;
    Risk --> |Kelly Position Sizing| Output[Final Output];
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