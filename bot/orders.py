from binance.exceptions import BinanceAPIException, BinanceOrderException
import requests
from bot.logging_config import get_logger

def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    """
    Places an order on the Binance Futures Testnet (USDT-M) REST API.
    
    Parameters:
        client (Client): An initialized binance.client.Client instance.
        symbol (str): The target trading pair (e.g. 'BTCUSDT').
        side (str): Order action, 'BUY' or 'SELL'.
        order_type (str): Execution type, 'MARKET' or 'LIMIT'.
        quantity (float): Order quantity in base asset units.
        price (float, optional): Order price, strictly required for LIMIT orders.
        
    Returns:
        dict: Raw API response from Binance Futures on success.
        
    Raises:
        BinanceAPIException: If Binance returns an API error code.
        BinanceOrderException: If python-binance client rejects the order parameters locally.
        requests.exceptions.RequestException: If a connection error, timeout, or DNS issue occurs.
        Exception: For any other unhandled runtime error.
    """
    logger = get_logger()
    
    # 1. Build the API payload parameters
    order_args = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }
    
    # LIMIT orders require 'price' and 'timeInForce'
    if order_type == "LIMIT":
        order_args["price"] = price
        # 'GTC' (Good Till Cancelled) is standard and required by Binance Futures API for limit orders
        order_args["timeInForce"] = "GTC"
        
    logger.info(f"Dispatching Futures {side} {order_type} order for {quantity} {symbol}...")
    logger.debug(f"Request Payload details sent to Binance Futures: {order_args}")
    
    try:
        # Place futures order using python-binance API
        response = client.futures_create_order(**order_args)
        
        logger.info(f"Order processed successfully by Testnet engine. Order ID: {response.get('orderId')}")
        logger.debug(f"Response Payload received from Binance Futures: {response}")
        
        return response
        
    except BinanceAPIException as e:
        logger.error(
            f"Binance API returned error! Status Code: {e.status_code} | "
            f"Error Code: {e.code} | Message: {e.message}"
        )
        # Log response details if available
        if hasattr(e, 'response') and e.response is not None:
            logger.debug(f"Binance API Raw Response Body: {e.response.text}")
        raise
        
    except BinanceOrderException as e:
        logger.error(f"Binance local client validation failed! Message: {e.message}")
        raise
        
    except requests.exceptions.Timeout as e:
        logger.critical(f"Request timeout connecting to Binance Futures Testnet: {e}")
        raise
        
    except requests.exceptions.ConnectionError as e:
        logger.critical(f"Network connection error, failed to reach Binance Futures Testnet: {e}")
        raise
        
    except requests.exceptions.RequestException as e:
        logger.critical(f"General HTTP transport network error: {e}")
        raise
        
    except Exception as e:
        logger.critical(f"Unexpected operational failure: {e}", exc_info=True)
        raise
