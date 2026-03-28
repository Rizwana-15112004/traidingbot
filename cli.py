import argparse
import sys
import os
from bot.logging_config import setup_logging
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.client import BinanceFuturesClient
from bot.orders import create_order

def main():
    # Setup logging
    logger = setup_logging()
    
    parser = argparse.ArgumentParser(description="Simplified Trading Bot for Binance Futures Testnet")
    
    # Mode
    parser.add_argument("--interactive", action="store_true", help="Run in interactive mode")
    parser.add_argument("--mock", action="store_true", help="Run in mock mode (no API keys required)")
    
    # API Credentials (can be passed via env vars or args)
    parser.add_argument("--api-key", help="Binance Testnet API Key", default=os.getenv("BINANCE_API_KEY"))
    parser.add_argument("--api-secret", help="Binance Testnet API Secret", default=os.getenv("BINANCE_API_SECRET"))
    
    # Order parameters (optional if interactive)
    parser.add_argument("--symbol", help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", help="Order side (BUY/SELL)")
    parser.add_argument("--type", help="Order type (MARKET/LIMIT)")
    parser.add_argument("--quantity", help="Order quantity")
    parser.add_argument("--price", help="Limit price (required for LIMIT)")
    
    args = parser.parse_args()
    
    # Interactive Mode
    if args.interactive:
        print("\n--- Interactive Trading Bot ---")
        if not args.api_key:
            args.api_key = input("Enter Binance Testnet API Key: ").strip()
        if not args.api_secret:
            args.api_secret = input("Enter Binance Testnet API Secret: ").strip()
        
        args.symbol = args.symbol or input("Enter symbol (e.g., BTCUSDT): ").strip().upper() or "BTCUSDT"
        args.side = args.side or input("Enter side (BUY/SELL): ").strip().upper()
        args.type = args.type or input("Enter type (MARKET/LIMIT): ").strip().upper()
        args.quantity = args.quantity or input("Enter quantity: ").strip()
        if args.type == "LIMIT" and not args.price:
            args.price = input("Enter price: ").strip()
    
    # 1. Validate Credentials & Required Inputs
    if not args.mock and (not args.api_key or not args.api_secret):
        logger.error("API Key and Secret are required.")
        print("\n[ERROR] Missing API credentials. Use --api-key/--api-secret, env vars, or --interactive.")
        print("[TIP] You can also use --mock to test without real keys.")
        sys.exit(1)
        
    if not all([args.symbol, args.side, args.type, args.quantity]):
        logger.error("Missing required order parameters.")
        print("\n[ERROR] Missing required order parameters (symbol, side, type, quantity).")
        sys.exit(1)
        
    try:
        # 2. Validate Inputs
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
        
        if args.mock:
            print("\n!!! RUNNING IN MOCK MODE !!!")
        
        print("\n--- Order Request Summary ---")
        print(f"Symbol:   {symbol}")
        print(f"Side:     {side}")
        print(f"Type:     {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price:    {price}")
        print("-----------------------------\n")
        
        # 3. Initialize Client
        client = BinanceFuturesClient(args.api_key, args.api_secret, mock=args.mock)
        
        # 4. Place Order
        print("Sending order request...")
        response = create_order(client, symbol, side, order_type, quantity, price)
        
        # 5. Handle Response
        if "error" in response:
            print(f"\n[FAILED] {response['error']}")
        else:
            print("\n[SUCCESS] Order Placed!")
            print(f"Order ID:      {response.get('orderId')}")
            print(f"Status:        {response.get('status')}")
            print(f"Executed Qty:  {response.get('executedQty')}")
            print(f"Avg Price:     {response.get('avgPrice', 'N/A')}")
            
    except ValueError as ve:
        logger.warning(f"Validation Error: {ve}")
        print(f"\n[INVALID INPUT] {ve}")
    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        print(f"\n[ERROR] {e}")

if __name__ == "__main__":
    main()
