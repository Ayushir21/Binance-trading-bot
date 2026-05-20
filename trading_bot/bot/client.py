"""Binance Futures API client wrapper."""

import hashlib
import hmac
import time
from typing import Dict, Any, Optional
import requests
from decimal import Decimal
import logging

logger = logging.getLogger("trading_bot")


class BinanceAPIError(Exception):
    """Exception for Binance API errors."""
    pass


class BinanceFuturesClient:
    """
    Binance Futures (USDT-M) Testnet client.
    
    Attributes:
        base_url: API base URL
        api_key: Binance API key
        api_secret: Binance API secret
    """
    
    # Testnet base URL
    BASE_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: str, api_secret: str):
        """
        Initialize Binance Futures client.
        
        Args:
            api_key: Your Binance API key
            api_secret: Your Binance API secret
            
        Raises:
            ValueError: If API key or secret is empty
        """
        if not api_key or not api_secret:
            raise ValueError("API key and secret cannot be empty")
        
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        
        logger.info(f"Initialized BinanceFuturesClient with API key: {api_key[:8]}...")
    
    def _generate_signature(self, query_string: str) -> str:
        """
        Generate HMAC SHA256 signature for request.
        
        Args:
            query_string: Request query string
            
        Returns:
            Signature string
        """
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
    
    def _request(
        self,
        method: str,
        endpoint: str,
        params: Dict[str, Any] = None,
        is_signed: bool = False
    ) -> Dict[str, Any]:
        """
        Make HTTP request to Binance API.
        
        Args:
            method: HTTP method (GET, POST, DELETE)
            endpoint: API endpoint path
            params: Request parameters
            is_signed: Whether request needs signature
            
        Returns:
            Response JSON as dictionary
            
        Raises:
            BinanceAPIError: If API request fails
        """
        url = f"{self.BASE_URL}{endpoint}"
        headers = {"X-MBX-APIKEY": self.api_key}
        
        if params is None:
            params = {}
        
        # Add timestamp for signed requests
        if is_signed:
            params["timestamp"] = int(time.time() * 1000)
            query_string = "&".join(
                f"{k}={v}" for k, v in sorted(params.items())
            )
            params["signature"] = self._generate_signature(query_string)
        
        try:
            logger.debug(f"{method} {endpoint} with params: {params}")
            
            response = self.session.request(
                method=method,
                url=url,
                params=params,
                headers=headers,
                timeout=10
            )
            
            response.raise_for_status()
            data = response.json()
            
            logger.debug(f"Response: {data}")
            return data
            
        except requests.exceptions.Timeout:
            error_msg = f"API request timeout: {endpoint}"
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
            
        except requests.exceptions.ConnectionError:
            error_msg = f"Connection error: {endpoint}"
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
            
        except requests.exceptions.HTTPError as e:
            error_msg = f"HTTP Error {e.response.status_code}: {e.response.text}"
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
            
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: Decimal,
        price: Optional[Decimal] = None
    ) -> Dict[str, Any]:
        """
        Place an order on Binance Futures.
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: BUY or SELL
            order_type: MARKET or LIMIT
            quantity: Order quantity
            price: Price (required for LIMIT orders)
            
        Returns:
            Order response from API
            
        Raises:
            BinanceAPIError: If order placement fails
            ValueError: If parameters are invalid
        """
        if order_type == "LIMIT" and price is None:
            raise ValueError("Price is required for LIMIT orders")
        
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": str(quantity),
        }
        
        if order_type == "LIMIT":
            params["price"] = str(price)
            params["timeInForce"] = "GTC"  # Good-Till-Cancelled
        
        logger.info(
            f"Placing {order_type} {side} order: "
            f"{symbol} qty={quantity} price={price}"
        )
        
        response = self._request(
            method="POST",
            endpoint="/fapi/v1/order",
            params=params,
            is_signed=True
        )
        
        logger.info(f"Order placed successfully: {response.get('orderId')}")
        return response
    
    def get_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Get order status from Binance.
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
            
        Returns:
            Order details
            
        Raises:
            BinanceAPIError: If request fails
        """
        params = {
            "symbol": symbol,
            "orderId": order_id
        }
        
        return self._request(
            method="GET",
            endpoint="/fapi/v1/order",
            params=params,
            is_signed=True
        )
    
    def cancel_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Cancel an open order.
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
            
        Returns:
            Cancelled order details
            
        Raises:
            BinanceAPIError: If request fails
        """
        params = {
            "symbol": symbol,
            "orderId": order_id
        }
        
        logger.info(f"Cancelling order {order_id} for {symbol}")
        
        return self._request(
            method="DELETE",
            endpoint="/fapi/v1/order",
            params=params,
            is_signed=True
        )
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Get account information.
        
        Returns:
            Account details
            
        Raises:
            BinanceAPIError: If request fails
        """
        return self._request(
            method="GET",
            endpoint="/fapi/v1/account",
            is_signed=True
        )
    
    def get_server_time(self) -> int:
        """
        Get server time from Binance.
        
        Returns:
            Server timestamp in milliseconds
            
        Raises:
            BinanceAPIError: If request fails
        """
        response = self._request(
            method="GET",
            endpoint="/fapi/v1/time"
        )
        return response.get("serverTime")
