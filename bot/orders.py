import time
from binance.exceptions import BinanceAPIException, BinanceOrderException
from bot.logging_config import logger


def get_final_order_status(client, symbol, order_id, retries=3, delay=0.5):
    """
    Poll the order a few times to get final fill data.
    MARKET orders usually fill within milliseconds, but the initial
    create_order response often reflects the 'just submitted' state (status=NEW),
    not the 'just filled' state. This closes that gap.
    """
    order = None
    for _ in range(retries):
        try:
            # Poll the order status
            order = client.futures_get_order(symbol=symbol, orderId=order_id)
            if order.get("status") in ("FILLED", "PARTIALLY_FILLED", "CANCELED", "REJECTED", "EXPIRED"):
                return order
            time.sleep(delay)
        except BinanceAPIException as e:
            logger.error(f"Error polling order status: {e}")
            break
    return order


def place_order(client, symbol, side, order_type, quantity, price=None):
    # Prepare order parameters
    order_params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    # Add price and timeInForce for LIMIT orders
    if order_type == "LIMIT":
        order_params["price"] = price
        order_params["timeInForce"] = "GTC"

    # Log the order request
    logger.info(f"Placing order request: {order_params}")
    print("\n--- Order Request Summary ---")
    for k, v in order_params.items():
        print(f"{k}: {v}")

    # Place the order and handle exceptions
    try:
        response = client.futures_create_order(**order_params)
        logger.info(f"Initial order response: {response}")

        # For MARKET orders, poll briefly to get real fill data
        if order_type == "MARKET":
            final = get_final_order_status(client, symbol, response.get("orderId"))
            if final:
                response = final
                logger.info(f"Final order status after polling: {response}")

        # Display the order response
        print("\n--- Order Response ---")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice', 'N/A')}")
        print("\nOrder placed successfully.")

        return response

    # Handle exceptions and log errors
    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e}")
        print(f"\nOrder failed (API error): {e.message}")
        return None

    # Handle order-specific exceptions
    except BinanceOrderException as e:
        logger.error(f"Order error: {e}")
        print(f"\nOrder failed (order error): {e}")
        return None

    except Exception as e:
        logger.error(f"Unexpected/network error: {e}")
        print(f"\nOrder failed (network/unexpected error): {e}")
        return None