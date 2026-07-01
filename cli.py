import argparse
from bot.client import get_client
from bot.validators import validate_order_input, ValidationError
from bot.orders import place_order
from bot.logging_config import logger


def prompt_if_missing(args):
    """Fill in any missing CLI args interactively, with helpful explanations."""

    # Prompt for missing arguments
    if not args.symbol:
        print("\nSymbol is the trading pair you want to trade, e.g. BTCUSDT, ETHUSDT.")
        args.symbol = input("Enter symbol: ").strip()

    # Prompt for side (BUY/SELL) if not provided
    if not args.side:
        print("\nSide tells the bot whether you're buying or selling.")
        while True:
            side = input("Enter side (BUY/SELL): ").strip().upper()
            if side in ("BUY", "SELL"):
                args.side = side
                break
            print("Please type exactly BUY or SELL.")

    # Prompt for order type (MARKET/LIMIT) if not provided
    if not args.order_type:
        print("\nOrder type: MARKET executes immediately at current price.")
        print("   LIMIT only executes at a price you set (or better).")
        while True:
            order_type = input("Enter order type (MARKET/LIMIT): ").strip().upper()
            if order_type in ("MARKET", "LIMIT"):
                args.order_type = order_type
                break
            print("Please type exactly MARKET or LIMIT.")

    # Prompt for quantity if not provided
    if not args.quantity:
        print("\nQuantity is how much of the asset you want to buy/sell, e.g. 0.01")
        args.quantity = input("Enter quantity: ").strip()

    # Prompt for price if it's a LIMIT order and price is not provided
    if args.order_type == "LIMIT" and not args.price:
        print("\nLIMIT orders require a price — the exact price you want to trade at.")
        args.price = input("Enter price: ").strip()

    return args


def main():
    parser = argparse.ArgumentParser(
        description="Simplified Binance Futures Testnet Trading Bot. "
                     "Run with no arguments to be guided step by step."
    )
    # Add command-line arguments for order parameters
    parser.add_argument("--symbol", required=False, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=False, help="BUY or SELL")
    parser.add_argument("--type", required=False, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=False, help="Order quantity")
    parser.add_argument("--price", required=False, help="Price (required for LIMIT orders)")

    args = parser.parse_args()
    args = prompt_if_missing(args)

    try:
        symbol, side, order_type, quantity, price = validate_order_input(
            args.symbol, args.side, args.order_type, args.quantity, args.price
        )
    except ValidationError as e:
        logger.error(f"Validation error: {e}")
        print(f"\nInvalid input: {e}")
        return

    try:
        client = get_client()
    except Exception as e:
        print(f"\nCould not connect to Binance: {e}")
        return

    place_order(client, symbol, side, order_type, quantity, price)


if __name__ == "__main__":
    main()