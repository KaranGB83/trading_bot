import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import logger

load_dotenv()

def get_client():
    """
    Binance API client initialization with error handling and logging.
    """
    # Load API credentials from environment variables
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    # Validate that API credentials are present
    if not api_key or not api_secret:
        raise ValueError("API key/secret not found. Check your .env file.")

    # Initialize the Binance client with testnet enabled
    try:
        client = Client(api_key, api_secret, testnet=True)
        client.futures_ping()  # basic connectivity check
        logger.info("Successfully connected to Binance Futures Testnet.")
        return client
    except BinanceAPIException as e:
        logger.error(f"Binance API error while connecting: {e}")
        raise
    except Exception as e:
        logger.error(f"Network/connection error: {e}")
        raise