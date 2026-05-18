import re
from bot.logging_config import get_logger

def validate_order_params(symbol, side, order_type, quantity, price=None):
    """
    Validates and standardizes order parameters.
    
    Parameters:
        symbol (str): Trading pair (e.g. BTCUSDT).
        side (str): BUY or SELL.
        order_type (str): MARKET or LIMIT.
        quantity (str/float/int): Order quantity.
        price (str/float/int, optional): Price for LIMIT orders.
        
    Returns:
        dict: Validated and sanitized parameters:
              {
                  "symbol": str (uppercase),
                  "side": str (uppercase),
                  "type": str (uppercase),
                  "quantity": float,
                  "price": float or None
              }
              
    Raises:
        ValueError: If any parameter fails validation constraints.
    """
    logger = get_logger()
    logger.debug(
        f"Initiating input validation: symbol={symbol}, side={side}, "
        f"type={order_type}, quantity={quantity}, price={price}"
    )

    # 1. Validate Symbol
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Trading symbol must be a non-empty string.")
    
    symbol_clean = symbol.strip().upper()
    # Matches alphanumeric strings of typical Binance symbol lengths (e.g., BTCUSDT, DOGEUSDT, 1000SHIBUSDT)
    if not re.match(r"^[A-Z0-9]{3,20}$", symbol_clean):
        raise ValueError(
            f"Invalid symbol structure: '{symbol}'. Must be 3-20 uppercase alphanumeric characters (e.g., BTCUSDT)."
        )

    # 2. Validate Side
    if not side or not isinstance(side, str):
        raise ValueError("Order side must be a string ('BUY' or 'SELL').")
    
    side_clean = side.strip().upper()
    if side_clean not in ("BUY", "SELL"):
        raise ValueError(f"Invalid order side: '{side}'. Must be either 'BUY' or 'SELL'.")

    # 3. Validate Order Type
    if not order_type or not isinstance(order_type, str):
        raise ValueError("Order type must be a string ('MARKET' or 'LIMIT').")
        
    type_clean = order_type.strip().upper()
    if type_clean not in ("LIMIT", "MARKET"):
        raise ValueError(f"Invalid order type: '{order_type}'. Only 'LIMIT' and 'MARKET' are supported.")

    # 4. Validate Quantity
    if quantity is None:
        raise ValueError("Quantity is required.")
    try:
        qty_val = float(quantity)
    except (ValueError, TypeError):
        raise ValueError(f"Quantity must be a numeric value. Received: {quantity}")

    if qty_val <= 0:
        raise ValueError(f"Quantity must be a positive number greater than zero. Received: {qty_val}")

    # 5. Validate Price
    price_val = None
    if type_clean == "LIMIT":
        if price is None or str(price).strip() == "":
            raise ValueError("Price is strictly required for 'LIMIT' orders.")
        try:
            price_val = float(price)
        except (ValueError, TypeError):
            raise ValueError(f"Price must be a numeric value for LIMIT orders. Received: {price}")
            
        if price_val <= 0:
            raise ValueError(f"Price must be a positive number greater than zero for LIMIT orders. Received: {price_val}")
    else:
        # For MARKET orders, price is not used
        if price is not None and str(price).strip() != "":
            logger.warning(f"Price '{price}' was supplied for a MARKET order. It will be ignored.")

    logger.debug(
        f"Validation passed. Sanitized parameters: symbol={symbol_clean}, "
        f"side={side_clean}, type={type_clean}, qty={qty_val}, price={price_val}"
    )

    return {
        "symbol": symbol_clean,
        "side": side_clean,
        "type": type_clean,
        "quantity": qty_val,
        "price": price_val
    }
