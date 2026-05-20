# Binance Futures Trading Bot - Testnet

A simplified Python trading bot for placing orders on Binance Futures (USDT-M) Testnet with proper logging, validation, and error handling.

## Features

- ✅ **Market & Limit Orders**: Place both MARKET and LIMIT orders
- ✅ **BUY/SELL Support**: Support for both buy and sell sides
- ✅ **Input Validation**: Comprehensive validation for all parameters
- ✅ **Structured Code**: Clean separation of concerns (client, orders, validators)
- ✅ **Logging**: Detailed logging to file and console
- ✅ **Error Handling**: Robust exception handling for API errors and network failures
- ✅ **CLI Interface**: Easy-to-use command-line interface with argument parsing

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py              # Package initialization
│   ├── client.py                # Binance API client wrapper
│   ├── orders.py                # Order placement logic
│   ├── validators.py            # Input validation
│   └── logging_config.py        # Logging configuration
├── cli.py                        # CLI entry point
├── requirements.txt              # Python dependencies
├── README.md                     # This file
└── logs/                         # Log files (auto-created)
```

## Setup

### 1. Prerequisites

- Python 3.8 or higher
- Binance Futures Testnet account

### 2. Create Binance Testnet Account

1. Go to: https://testnet.binancefuture.com/
2. Create an account (use test email)
3. Navigate to **Account** → **API Management**
4. Create a new API key with the following permissions:
   - Enable Futures trading (USDT-M)
   - Enable Reading
   - Enable Spot Trading (optional)

### 3. Install Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Usage

### Basic Example: Market Order

```bash
python cli.py \
  -k "YOUR_API_KEY" \
  -s "YOUR_API_SECRET" \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --qty 0.001
```

### Example: Limit Order

```bash
python cli.py \
  -k "YOUR_API_KEY" \
  -s "YOUR_API_SECRET" \
  --symbol ETHUSDT \
  --side SELL \
  --type LIMIT \
  --qty 1.0 \
  --price 2000
```

### Example: Using Custom Log Directory

```bash
python cli.py \
  -k "YOUR_API_KEY" \
  -s "YOUR_API_SECRET" \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --qty 0.001 \
  --log-dir my_logs
```

## Command Line Arguments

```
Positional Arguments:
  -k, --api-key          Binance API key (required)
  -s, --api-secret       Binance API secret (required)

Order Parameters:
  --symbol               Trading symbol (e.g., BTCUSDT) (required)
  --side                 BUY or SELL (required)
  --type                 MARKET or LIMIT (required)
  --qty                  Order quantity (required)
  --price                Order price (required for LIMIT orders)

Options:
  --log-dir              Directory for log files (default: logs)
  -h, --help             Show help message
```

## Output

### Console Output

```
============================================================
BINANCE FUTURES TRADING BOT - TESTNET
============================================================

✓ Connected to Binance Testnet

============================================================
ORDER REQUEST SUMMARY
============================================================
Symbol:            BTCUSDT
Side:              BUY
Type:              MARKET
Quantity:          0.001
============================================================

============================================================
ORDER RESPONSE
============================================================
Order ID:          12345678
Symbol:            BTCUSDT
Side:              BUY
Type:              MARKET
Original Qty:      0.001
Executed Qty:      0.001
Status:            FILLED
Average Price:     45000.50
Create Time:       1234567890123
============================================================

✓ ORDER PLACED SUCCESSFULLY
```

### Log Files

Logs are created in the `logs/` directory with filename format: `trading_bot_YYYYMMDD_HHMMSS.log`

Log entries include:
- API request/response details
- Validation errors
- Connection errors
- Order placement status

Example log entry:
```
2024-01-15 14:30:45 - trading_bot - INFO - Placing MARKET BUY order: BTCUSDT qty=0.001 price=None
2024-01-15 14:30:46 - trading_bot - INFO - Order placed successfully: 12345678
```

## Error Handling

The bot handles various error scenarios:

1. **Validation Errors**: Invalid symbol, side, order type, or quantity
   - Clear error messages explaining what's wrong
   - Logged to file and console

2. **API Errors**: 
   - Authentication failures (invalid API key/secret)
   - Order validation failures
   - Insufficient balance
   - Logged with full error details

3. **Network Errors**:
   - Connection timeouts
   - Temporary network issues
   - Graceful error messages

4. **Unexpected Errors**:
   - Caught and logged with full stack trace
   - User-friendly error message displayed

## Assumptions

1. **Testnet Only**: This bot is configured for Binance Futures Testnet
   - Base URL: `https://testnet.binancefuture.com`
   - Never uses real funds

2. **USDT Margin**: Only supports USDT-M (margin) futures contracts

3. **GTC Orders**: Limit orders use Good-Till-Cancelled (GTC) time in force
   - Order remains open until filled or manually cancelled

4. **No Position Management**: Current version focuses on order placement
   - Does not monitor open positions
   - Does not implement stop-loss or take-profit

5. **Decimal Precision**: Uses Python's `Decimal` for price/quantity
   - Avoids floating-point precision issues
   - Suitable for financial calculations

## Testing with Sample Orders

Here are suggested test scenarios:

### Test 1: Market Buy Order
```bash
python cli.py -k "API_KEY" -s "API_SECRET" --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

### Test 2: Limit Sell Order
```bash
python cli.py -k "API_KEY" -s "API_SECRET" --symbol ETHUSDT --side SELL --type LIMIT --qty 1.0 --price 2000
```

### Test 3: Validation Error (missing price)
```bash
python cli.py -k "API_KEY" -s "API_SECRET" --symbol BTCUSDT --side BUY --type LIMIT --qty 0.001
# Should fail: "Price is required for LIMIT orders"
```

### Test 4: Validation Error (invalid symbol)
```bash
python cli.py -k "API_KEY" -s "API_SECRET" --symbol BTC --side BUY --type MARKET --qty 0.001
# Should fail: "Expected format: BASEASSET + USDT"
```

## Log File Examples

### MARKET Order Log
```
2024-01-15 14:25:30 - trading_bot - INFO - ============================================================
2024-01-15 14:25:30 - trading_bot - INFO - Trading Bot Started
2024-01-15 14:25:30 - trading_bot - INFO - ============================================================
2024-01-15 14:25:30 - trading_bot - INFO - Symbol: BTCUSDT, Side: BUY, Type: MARKET
2024-01-15 14:25:30 - trading_bot - INFO - Initializing Binance Futures client...
2024-01-15 14:25:30 - trading_bot - INFO - Initialized BinanceFuturesClient with API key: XXXXXXXX...
2024-01-15 14:25:31 - trading_bot - DEBUG - GET /fapi/v1/time with params: {}
2024-01-15 14:25:31 - trading_bot - DEBUG - Response: {'serverTime': 1705334731123}
2024-01-15 14:25:31 - trading_bot - INFO - Connected to Binance (server time: 1705334731123)
2024-01-15 14:25:31 - trading_bot - INFO - OrderManager initialized
2024-01-15 14:25:31 - trading_bot - INFO - Placing order...
2024-01-15 14:25:31 - trading_bot - INFO - Placing MARKET BUY order: BTCUSDT qty=0.001 price=None
2024-01-15 14:25:31 - trading_bot - DEBUG - POST /fapi/v1/order with params: {...}
2024-01-15 14:25:32 - trading_bot - DEBUG - Response: {'orderId': 12345678, 'status': 'FILLED', ...}
2024-01-15 14:25:32 - trading_bot - INFO - Order placed successfully: 12345678
2024-01-15 14:25:32 - trading_bot - INFO - ✓ Order placed successfully!
2024-01-15 14:25:32 - trading_bot - INFO - Trading Bot Ended
```

### LIMIT Order Log
```
2024-01-15 14:30:45 - trading_bot - INFO - Symbol: ETHUSDT, Side: SELL, Type: LIMIT
2024-01-15 14:30:45 - trading_bot - INFO - Placing LIMIT SELL order: ETHUSDT qty=1.0 price=2000
2024-01-15 14:30:46 - trading_bot - DEBUG - Response: {'orderId': 87654321, 'status': 'NEW', ...}
2024-01-15 14:30:46 - trading_bot - INFO - Order placed successfully: 87654321
```

## Troubleshooting

### "Invalid API Key/Secret"
- Verify your API key and secret are correct
- Check that API key is enabled for Testnet
- Ensure no extra spaces in credentials

### "Connection Error"
- Check internet connection
- Verify Binance testnet is accessible
- Try again after a few seconds

### "Invalid Symbol"
- Use format like BTCUSDT, ETHUSDT
- Symbol must end with USDT
- Symbol is case-insensitive in input (auto-converted)

### "Price is required for LIMIT orders"
- Add `--price` parameter for LIMIT orders
- Example: `--type LIMIT --qty 1.0 --price 45000`

### "Quantity must be positive"
- Quantity must be > 0
- Use decimal numbers like 0.001, 1.5, etc.

## Future Enhancements

Possible additions (Bonus features):

1. **Advanced Order Types**:
   - Stop-Loss orders
   - Stop-Limit orders
   - OCO (One-Cancels-Other) orders
   - TWAP (Time-Weighted Average Price)
   - Grid trading

2. **Enhanced CLI**:
   - Interactive menu system
   - Real-time price monitoring
   - Order status tracking

3. **UI/Dashboard**:
   - Web-based interface
   - Real-time order updates
   - Account balance display

## API References

- Binance Futures API Docs: https://binance-docs.github.io/apidocs/futures/en/
- Testnet URL: https://testnet.binancefuture.com
- REST API Documentation: https://binance-docs.github.io/apidocs/futures/en/#change-log

## License

MIT License - Use freely for educational and trading purposes.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review log files for detailed error information
3. Verify API credentials and network connectivity
