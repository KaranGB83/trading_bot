# Binance Futures Testnet Trading Bot

A simple Python CLI tool for placing MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Setup

1. Clone the repository:

```bash
git clone <your-repo-url>
cd trading_bot
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file with your Binance Testnet credentials:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

You can model this file on `.env.example` if present, or create it manually. Generate testnet API keys at https://testnet.binancefuture.com.

## Usage

### Direct CLI flags

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Interactive mode

If you run the CLI without arguments, it will prompt you for any missing values and explain each input:

```bash
python cli.py
```

### LIMIT order example

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 70000
```

## Logging

Application logs are written to `trading_bot.log` in the project root.

## Assumptions

- This bot is intended for Binance Futures Testnet only and is not mainnet-compatible without code changes.
- It supports USDT-M futures trading only.
- LIMIT orders use GTC time-in-force.
- MARKET order status is polled briefly after submission to capture more accurate fill data, since Binance's initial response may still show `NEW`.
