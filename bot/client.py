from binance.client import Client
import logging

class BinanceFuturesClient:
    def __init__(self, api_key: str = None, api_secret: str = None, testnet: bool = True, mock: bool = False):
        """Initializes the Binance Futures Client."""
        self.logger = logging.getLogger("trading_bot.client")
        self.mock = mock
        
        if self.mock:
            self.logger.info("Client initialized in MOCK mode. No real API calls will be made.")
            self.client = None
            return

        self.client = Client(api_key, api_secret, testnet=testnet)
        
        # Testnet URL for Futures (USDT-M)
        if testnet:
            self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi/v1'
            self.logger.info("Client initialized in TESTNET mode.")
        else:
            self.logger.info("Client initialized in MAINNET mode.")

    def place_futures_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        """Places an order on Binance Futures."""
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }
        
        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders.")
            params["price"] = price
            params["timeInForce"] = "GTC"  # Good Till Cancelled
            
        try:
            self.logger.info(f"Placing {order_type} {side} order for {symbol}: qty={quantity}, price={price}")
            
            if self.mock:
                # Simulate a successful response
                import random
                import time
                response = {
                    "orderId": random.randint(10000000, 99999999),
                    "symbol": symbol,
                    "status": "FILLED" if order_type == "MARKET" else "NEW",
                    "clientOrderId": f"mock_{int(time.time())}",
                    "executedQty": quantity if order_type == "MARKET" else "0.000",
                    "avgPrice": str(price) if price else "65000.00",
                    "side": side,
                    "type": order_type
                }
                self.logger.info(f"MOCK Order placed successfully: orderID={response.get('orderId')}")
                return response

            # Send the real request
            response = self.client.futures_create_order(**params)
            
            self.logger.info(f"Order placed successfully: orderID={response.get('orderId')}")
            return response
        except Exception as e:
            self.logger.error(f"Failed to place order: {str(e)}")
            raise e
