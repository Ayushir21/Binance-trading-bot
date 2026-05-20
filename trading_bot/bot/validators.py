"""Input validation for trading bot parameters."""

import re
from typing import Tuple
from decimal import Decimal


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol format.
    
    Args:
        symbol: Trading pair symbol (e.g., BTCUSDT)
        
    Returns:
        Validated symbol in uppercase
        
    Raises:
        ValidationError: If symbol format is invalid
    """
    symbol = symbol.strip().upper()
    
    if not symbol:
        raise ValidationError("Symbol cannot be empty")
    
    if not re.match(r'^[A-Z]+USDT$', symbol):
        raise ValidationError(
            f"Invalid symbol format: {symbol}. "
            "Expected format: BASEASSET + USDT (e.g., BTCUSDT)"
        )
    
    if len(symbol) < 7:  # Minimum: AUSDT (5 + 4 for USDT)
        raise ValidationError(f"Symbol too short: {symbol}")
    
    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.
    
    Args:
        side: Order side (BUY or SELL)
        
    Returns:
        Validated side in uppercase
        
    Raises:
        ValidationError: If side is invalid
    """
    side = side.strip().upper()
    
    if side not in ["BUY", "SELL"]:
        raise ValidationError(
            f"Invalid side: {side}. Must be 'BUY' or 'SELL'"
        )
    
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.
    
    Args:
        order_type: Order type (MARKET or LIMIT)
        
    Returns:
        Validated order type in uppercase
        
    Raises:
        ValidationError: If order type is invalid
    """
    order_type = order_type.strip().upper()
    
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValidationError(
            f"Invalid order type: {order_type}. Must be 'MARKET' or 'LIMIT'"
        )
    
    return order_type


def validate_quantity(quantity: str) -> Decimal:
    """
    Validate order quantity.
    
    Args:
        quantity: Order quantity as string
        
    Returns:
        Validated quantity as Decimal
        
    Raises:
        ValidationError: If quantity is invalid
    """
    try:
        qty = Decimal(quantity.strip())
    except:
        raise ValidationError(f"Invalid quantity: {quantity}. Must be a number")
    
    if qty <= 0:
        raise ValidationError(f"Quantity must be positive, got: {qty}")
    
    if qty > Decimal("1000000"):
        raise ValidationError(
            f"Quantity too large: {qty}. "
            "Reasonable maximum: 1,000,000"
        )
    
    return qty


def validate_price(price: str) -> Decimal:
    """
    Validate limit order price.
    
    Args:
        price: Order price as string
        
    Returns:
        Validated price as Decimal
        
    Raises:
        ValidationError: If price is invalid
    """
    try:
        p = Decimal(price.strip())
    except:
        raise ValidationError(f"Invalid price: {price}. Must be a number")
    
    if p <= 0:
        raise ValidationError(f"Price must be positive, got: {p}")
    
    if p > Decimal("999999999"):
        raise ValidationError(
            f"Price too large: {p}. "
            "Reasonable maximum: 999,999,999"
        )
    
    return p


def validate_all_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: str = None
) -> Tuple[str, str, str, Decimal, Decimal]:
    """
    Validate all order parameters at once.
    
    Args:
        symbol: Trading pair symbol
        side: BUY or SELL
        order_type: MARKET or LIMIT
        quantity: Order quantity
        price: Price (required for LIMIT orders)
        
    Returns:
        Tuple of validated parameters
        
    Raises:
        ValidationError: If any parameter is invalid
    """
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_type = validate_order_type(order_type)
    validated_qty = validate_quantity(quantity)
    
    if validated_type == "LIMIT":
        if price is None or price.strip() == "":
            raise ValidationError(
                "Price is required for LIMIT orders"
            )
        validated_price = validate_price(price)
    else:
        validated_price = None
    
    return validated_symbol, validated_side, validated_type, validated_qty, validated_price
