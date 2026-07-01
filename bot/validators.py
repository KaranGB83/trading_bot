VALID_SIDES = {"BUY", "SELL"}
VALID_TYPES = {"MARKET", "LIMIT"}

class ValidationError(Exception):
    pass

def validate_order_input(symbol, side, order_type, quantity, price=None):
    """"
    Validates the input for placing an order.
    """
    # Normalize inputs
    symbol = symbol.upper().strip()
    side = side.upper().strip()
    order_type = order_type.upper().strip()

    # Validate symbol
    if not symbol.isalnum():
        raise ValidationError(f"Invalid symbol: {symbol}")

    # Validate side and order type
    if side not in VALID_SIDES:
        raise ValidationError(f"Side must be one of {VALID_SIDES}, got '{side}'")

    # Validate order type
    if order_type not in VALID_TYPES:
        raise ValidationError(f"Order type must be one of {VALID_TYPES}, got '{order_type}'")

    # Validate quantity
    try:
        quantity = float(quantity)
        if quantity <= 0:
            raise ValueError
    except ValueError:
        raise ValidationError(f"Quantity must be a positive number, got '{quantity}'")

    # Validate price for LIMIT orders
    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        try:
            price = float(price)
            if price <= 0:
                raise ValueError
        except ValueError:
            raise ValidationError(f"Price must be a positive number, got '{price}'")

    return symbol, side, order_type, quantity, price