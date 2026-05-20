"""Command-line interface for the trading bot."""

import sys
import argparse
import os
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from bot.client import BinanceFuturesClient, BinanceAPIError
from bot.orders import OrderManager
from bot.validators import ValidationError
from bot.logging_config import setup_logging
import logging


def create_parser() -> argparse.ArgumentParser:
    """
    Create argument parser for CLI.
    
    Returns:
        Configured ArgumentParser
    """
    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot - Testnet",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Place a market buy order
  python cli.py -k YOUR_API_KEY -s YOUR_SECRET --symbol BTCUSDT --side BUY --type MARKET --qty 0.001

  # Place a limit sell order
  python cli.py -k YOUR_API_KEY -s YOUR_SECRET --symbol ETHUSDT --side SELL --type LIMIT --qty 1.0 --price 2000
        """
    )
    
    # API credentials
    parser.add_argument(
        "-k", "--api-key",
        required=True,
        help="Binance API key"
    )
    parser.add_argument(
        "-s", "--api-secret",
        required=True,
        help="Binance API secret"
    )
    
    # Order parameters
    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading symbol (e.g., BTCUSDT)"
    )
    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order side"
    )
    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
        dest="order_type",
        help="Order type"
    )
    parser.add_argument(
        "--qty", "--quantity",
        required=True,
        dest="quantity",
        help="Order quantity"
    )
    parser.add_argument(
        "--price",
        required=False,
        help="Order price (required for LIMIT orders)"
    )
    
    # Options
    parser.add_argument(
        "--log-dir",
        default="logs",
        help="Directory for log files (default: logs)"
    )
    
    return parser


def display_welcome() -> None:
    """Display welcome message."""
    print("\n" + "="*60)
    print("BINANCE FUTURES TRADING BOT - TESTNET")
    print("="*60 + "\n")


def main() -> int:
    """
    Main CLI entry point.
    
    Returns:
        Exit code (0 for success, 1 for failure)
    """
    display_welcome()
    
    # Parse arguments
    parser = create_parser()
    args = parser.parse_args()
    
    # Setup logging
    logger = setup_logging(log_dir=args.log_dir)
    logger.info("="*60)
    logger.info("Trading Bot Started")
    logger.info("="*60)
    logger.info(f"Symbol: {args.symbol}, Side: {args.side}, Type: {args.order_type}")
    
    try:
        # Initialize client
        logger.info("Initializing Binance Futures client...")
        client = BinanceFuturesClient(
            api_key=args.api_key,
            api_secret=args.api_secret
        )
        
        # Test connection
        server_time = client.get_server_time()
        logger.info(f"Connected to Binance (server time: {server_time})")
        print(f"✓ Connected to Binance Testnet\n")
        
        # Initialize order manager
        manager = OrderManager(client)
        
        # Display order request summary
        print(manager.format_order_request(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        ))
        
        # Place order
        logger.info("Placing order...")
        response = manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )
        
        # Display response
        output = manager.format_order_response(response)
        print(output)
        
        # Success
        status = response.get("status", "UNKNOWN")
        if status in ["NEW", "FILLED", "PARTIALLY_FILLED"]:
            logger.info("✓ Order placed successfully!")
            print("✓ ORDER PLACED SUCCESSFULLY\n")
            return 0
        else:
            logger.warning(f"Order placed with status: {status}")
            print(f"⚠ Order placed with status: {status}\n")
            return 0
            
    except ValidationError as e:
        error_msg = f"Validation Error: {str(e)}"
        logger.error(error_msg)
        print(f"\n✗ {error_msg}\n")
        return 1
        
    except BinanceAPIError as e:
        error_msg = f"API Error: {str(e)}"
        logger.error(error_msg)
        print(f"\n✗ {error_msg}\n")
        return 1
        
    except KeyboardInterrupt:
        logger.info("Program interrupted by user")
        print("\n\n✗ Program interrupted\n")
        return 1
        
    except Exception as e:
        error_msg = f"Unexpected Error: {str(e)}"
        logger.error(error_msg, exc_info=True)
        print(f"\n✗ {error_msg}\n")
        return 1
        
    finally:
        logger.info("Trading Bot Ended")
        logger.info("="*60)


if __name__ == "__main__":
    sys.exit(main())
