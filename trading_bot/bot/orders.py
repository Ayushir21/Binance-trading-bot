"""Order management and placement logic."""

from typing import Dict, Any
from decimal import Decimal
from .client import BinanceFuturesClient, BinanceAPIError
from .validators import validate_all_params, ValidationError
import logging

logger = logging.getLogger("trading_bot")


class OrderManager:
    """
    Manages order placement and tracking.
    
    Attributes:
        client: BinanceFuturesClient instance
    """
    
    def __init__(self, client: BinanceFuturesClient):
        """
        Initialize OrderManager.
        
        Args:
            client: Configured BinanceFuturesClient
        """
        self.client = client
        logger.info("OrderManager initialized")
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: str,
        price: str = None
    ) -> Dict[str, Any]:
        """
        Place an order with validation.
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: BUY or SELL
            order_type: MARKET or LIMIT
            quantity: Order quantity
            price: Price (required for LIMIT)
            
        Returns:
            Order response
            
        Raises:
            ValidationError: If input validation fails
            BinanceAPIError: If API request fails
        """
        try:
            # Validate inputs
            validated_symbol, validated_side, validated_type, \
                validated_qty, validated_price = validate_all_params(
                    symbol, side, order_type, quantity, price
                )
            
            # Place order
            response = self.client.place_order(
                symbol=validated_symbol,
                side=validated_side,
                order_type=validated_type,
                quantity=validated_qty,
                price=validated_price
            )
            
            return response
            
        except ValidationError as e:
            logger.error(f"Validation error: {str(e)}")
            raise
        except BinanceAPIError as e:
            logger.error(f"API error: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error in place_order: {str(e)}")
            raise
    
    def format_order_response(self, response: Dict[str, Any]) -> str:
        """
        Format order response for display.
        
        Args:
            response: Raw order response from API
            
        Returns:
            Formatted string for display
        """
        output = "\n" + "="*60 + "\n"
        output += "ORDER RESPONSE\n"
        output += "="*60 + "\n"
        
        # Extract key fields
        order_id = response.get("orderId", "N/A")
        symbol = response.get("symbol", "N/A")
        side = response.get("side", "N/A")
        order_type = response.get("type", "N/A")
        quantity = response.get("origQty", "N/A")
        status = response.get("status", "N/A")
        executed_qty = response.get("executedQty", "0")
        avg_price = response.get("avgPrice", "0")
        create_time = response.get("time", "N/A")
        
        output += f"Order ID:          {order_id}\n"
        output += f"Symbol:            {symbol}\n"
        output += f"Side:              {side}\n"
        output += f"Type:              {order_type}\n"
        output += f"Original Qty:      {quantity}\n"
        output += f"Executed Qty:      {executed_qty}\n"
        output += f"Status:            {status}\n"
        output += f"Average Price:     {avg_price}\n"
        output += f"Create Time:       {create_time}\n"
        output += "="*60 + "\n"
        
        return output
    
    def format_order_request(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: Decimal,
        price: Decimal = None
    ) -> str:
        """
        Format order request summary.
        
        Args:
            symbol: Trading symbol
            side: BUY/SELL
            order_type: MARKET/LIMIT
            quantity: Order quantity
            price: Order price (if applicable)
            
        Returns:
            Formatted string for display
        """
        output = "\n" + "="*60 + "\n"
        output += "ORDER REQUEST SUMMARY\n"
        output += "="*60 + "\n"
        
        output += f"Symbol:            {symbol}\n"
        output += f"Side:              {side}\n"
        output += f"Type:              {order_type}\n"
        output += f"Quantity:          {quantity}\n"
        
        if order_type == "LIMIT" and price:
            output += f"Price:             {price}\n"
        
        output += "="*60 + "\n"
        
        return output
