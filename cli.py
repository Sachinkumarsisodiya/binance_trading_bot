import argparse
import sys
from bot.logging_config import setup_logging, get_logger
from bot.client import get_futures_client
from bot.validators import validate_order_params
from bot.orders import place_futures_order

def main():
    # Setup command line argument parser
    parser = argparse.ArgumentParser(
        description="Binance Futures USDT-M Testnet Trading Order CLI Utility.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    
    # Define required parameters
    parser.add_argument(
        "--symbol", "-s",
        type=str,
        required=True,
        help="Trading pair symbol (e.g. BTCUSDT, ETHUSDT)."
    )
    parser.add_argument(
        "--side", "-d",
        type=str,
        required=True,
        choices=["BUY", "SELL", "buy", "sell"],
        help="Order transaction side: BUY (Long) or SELL (Short)."
    )
    parser.add_argument(
        "--type", "-t",
        type=str,
        required=True,
        choices=["LIMIT", "MARKET", "limit", "market"],
        help="Order type: MARKET or LIMIT."
    )
    parser.add_argument(
        "--qty", "-q",
        type=str,
        required=True,
        help="Order quantity in units of the base asset (e.g. 0.005)."
    )
    parser.add_argument(
        "--price", "-p",
        type=str,
        default=None,
        help="Price per unit. STRICTLY REQUIRED for LIMIT orders. Ignored for MARKET orders."
    )
    
    # Define optional argument overrides
    parser.add_argument(
        "--api-key",
        type=str,
        default=None,
        help="Optional API key override (ignores bot/client.py configuration)."
    )
    parser.add_argument(
        "--api-secret",
        type=str,
        default=None,
        help="Optional API secret override (ignores bot/client.py configuration)."
    )

    # Parse command arguments
    args = parser.parse_args()

    # 1. Setup the logging configuration (dual logs to file & console)
    logger = setup_logging(log_filename="bot.log")
    logger.info("Initializing trading bot execution layer...")

    # 2. Input Parameter Sanitization and Validation
    try:
        sanitized_params = validate_order_params(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.qty,
            price=args.price
        )
    except ValueError as e:
        logger.error(f"Command line input validation failed: {str(e)}")
        print(f"\n❌ Validation Error: {e}", file=sys.stderr)
        sys.exit(1)

    # 3. Initialize Binance client
    try:
        client = get_futures_client(
            api_key=args.api_key,
            api_secret=args.api_secret
        )
    except ValueError as e:
        # Helpfully capture missing API key configuration
        logger.error(f"Configuration failure: {str(e)}")
        print(f"\n❌ Configuration Error:\n{e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        logger.exception("Failed to connect or initialize Binance Client.")
        print(f"\n❌ Connection Setup Error: {e}", file=sys.stderr)
        sys.exit(1)

    # 4. Dispatch the Order request to the Testnet
    try:
        response = place_futures_order(
            client=client,
            symbol=sanitized_params["symbol"],
            side=sanitized_params["side"],
            order_type=sanitized_params["type"],
            quantity=sanitized_params["quantity"],
            price=sanitized_params["price"]
        )
        
        # 5. Extract and print clean order execution summary
        order_id = response.get("orderId", "N/A")
        status = response.get("status", "N/A")
        executed_qty = response.get("executedQty", "N/A")
        avg_price = response.get("avgPrice", "0.0")
        
        # Fallback to general price if avgPrice is not returned or is zero in limit orders
        if float(avg_price) == 0.0 and response.get("price"):
            avg_price = response.get("price")
            
        print("\n" + "=" * 60)
        print("🎉 SUCCESS: Order placed on Binance Futures Testnet!")
        print("=" * 60)
        print(f"  Symbol:               {sanitized_params['symbol']}")
        print(f"  Side:                 {sanitized_params['side']}")
        print(f"  Order Type:           {sanitized_params['type']}")
        print(f"  Quantity:             {sanitized_params['quantity']}")
        if sanitized_params['price']:
            print(f"  Limit Price:          {sanitized_params['price']}")
        print("-" * 60)
        print(f"  Order ID:             {order_id}")
        print(f"  Execution Status:     {status}")
        print(f"  Executed Quantity:    {executed_qty}")
        print(f"  Avg Execution Price:  {avg_price}")
        print("=" * 60)
        print("Detailed logs recorded in bot.log\n")
        
    except Exception as e:
        logger.error(f"Order placement transaction failed: {str(e)}")
        print("\n" + "!" * 60)
        print("❌ ERROR: Order Execution Failed!")
        print("!" * 60)
        print(f"  Details: {e}")
        print("!" * 60)
        print("Check 'bot.log' for detailed debugging and raw API trace.\n", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
