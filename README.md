# Binance Futures Testnet Trading Bot

A simple Python CLI tool for placing MARKET and LIMIT orders on Binance Futures Testnet (USDT-M), built with clean separation between the API client layer and the CLI layer, structured logging, and input validation.

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py           # Binance client wrapper (testnet connection)
│   ├── orders.py           # Order placement logic + fill-status polling
│   ├── validators.py       # Input validation for CLI arguments
│   └── logging_config.py   # File-based logging setup
├── cli.py                  # CLI entry point (argparse, interactive fallback)
├── logs/
│   ├── sample_market_order.log
│   └── sample_limit_order.log
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

1. Clone the repository:

```bash
git clone https://github.com/KaranGB83/trading_bot.git
cd trading_bot
```

2. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate       # On Windows: venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file with your Binance Testnet credentials (use `.env.example` as a template):

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

Generate testnet API keys at [testnet.binancefuture.com](https://testnet.binancefuture.com).

## Usage

### Direct CLI flags

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### LIMIT order example

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 70000
```

### Interactive mode

Run the CLI with no arguments, and it will prompt you for any missing values with explanations for each field:

```bash
python cli.py
```

## Logging

Application logs are written to `trading_bot.log` in the project root, capturing every order request, API response, and error. Sample logs for both a MARKET and a LIMIT order are included in the `logs/` folder.

## Assumptions

- This bot is intended for Binance Futures Testnet only and is not mainnet-compatible without code changes.
- It supports USDT-M futures trading only.
- LIMIT orders use GTC (Good-Till-Cancelled) time-in-force.
- MARKET order status is polled briefly after submission to capture accurate fill data, since Binance's initial response may still show `status: NEW` even after the order fills.

## Tech Stack

- Python 3.12
- python-binance
- python-dotenv

## Connect to Author

**Karan Bhatre**
- GitHub: [@KaranGB83](https://github.com/KaranGB83)
- LinkedIn: [karan-bhatre](https://linkedin.com/in/karan-bhatre-912634322/)