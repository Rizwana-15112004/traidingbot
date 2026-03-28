# Binance Futures Trading Bot (Testnet)

A simplified Python application to place orders on the Binance Futures Testnet (USDT-M). This project is part of a technical assignment for Anything.ai.

## Features
- Place **MARKET** and **LIMIT** orders.
- Supports **BUY** and **SELL** sides.
- CLI interface with basic and **interactive** modes.
- Structured code with separate client, validation, and logging layers.
- Detailed logging of API requests, responses, and errors.
- Robust exception handling.

## Project Structure
```
trading_bot/
  bot/
    __init__.py
    client.py        # Binance client wrapper (API layer)
    orders.py        # Order placement logic
    validators.py    # Input validation
    logging_config.py # Centralized logging
  cli.py             # CLI entry point (Command layer)
  requirements.txt
  logs/              # Log files directory
```

## Setup Instructions

1. **Clone or Extract** the project directory.
2. **Create a Virtual Environment** (optional but recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Get Testnet API Keys**:
   - Go to [testnet.binancefuture.com](https://testnet.binancefuture.com) and create an account.
   - Generate your API Key and Secret.

## How to Run

### Option 1: CLI Arguments
```bash
python3 cli.py --api-key YOUR_KEY --api-secret YOUR_SECRET --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Option 2: Interactive Mode (Bonus)
```bash
python3 cli.py --interactive
```

### Option 4: Mock Mode (Bonus/Testing)
If you want to test the CLI flow and logging without using real API keys:
```bash
python3 cli.py --mock --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Assumptions
- The bot is designed for the **USDT-M Futures Testnet**.
- `BTCUSDT` is the primary symbol tested, but others are supported.
- `timeInForce` for LIMIT orders is hardcoded to `GTC` (Good Till Cancelled).
- Quantities and prices must meet Binance's minimum lot size/tick size requirements (the bot passes the values as provided).
- **Mock Mode**: A simulation layer is included to allow for UI/log testing without live API hits.

## Verification (Logs)
All API interactions are logged to `logs/trading_bot.log`.
- **MARKET Order Log**: Sent request with symbol, side, type, qty. Response includes `orderId`, `status`, `executedQty`.
- **LIMIT Order Log**: Sent request with price. Response includes `status: NEW`.
- **MOCK Orders**: Clearly labeled in the logs when the `--mock` flag is used.
