from bot.client import BinanceFuturesClient
import logging

logger = logging.getLogger("trading_bot.orders")

def create_order(client: BinanceFuturesClient, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """Business logic for creating and tracking an order."""
    try:
        response = client.place_futures_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        return response
    except Exception as e:
        logger.error(f"Error in order logic: {e}")
        return {"error": str(e), "success": False}
