# Quick Start Guide

## 1. Setup (First Time)

### Windows
```bash
# Run setup script
setup.bat

# Or manually:
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Linux/Mac
```bash
# Run setup script
bash setup.sh

# Or manually:
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 2. Get Binance Testnet Credentials

1. Go to: https://testnet.binancefuture.com/
2. Sign up / Login
3. Click Account → API Management
4. Create new API key:
   - Label: "Trading Bot"
   - Enable Futures: ✓
   - Enable Spot Trading: ✓ (optional)
5. Copy your API Key and Secret

## 3. Run a Market Order

```bash
python cli.py \
  -k "YOUR_API_KEY_HERE" \
  -s "YOUR_API_SECRET_HERE" \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --qty 0.001
```

Replace:
- `YOUR_API_KEY_HERE` → Your actual API key
- `YOUR_API_SECRET_HERE` → Your actual API secret

## 4. Run a Limit Order

```bash
python cli.py \
  -k "YOUR_API_KEY_HERE" \
  -s "YOUR_API_SECRET_HERE" \
  --symbol ETHUSDT \
  --side SELL \
  --type LIMIT \
  --qty 1.0 \
  --price 2500
```

## 5. Check Logs

Logs are saved in `logs/` directory:

```bash
# List all logs
ls logs/    # Linux/Mac
dir logs\   # Windows

# View latest log
tail logs/trading_bot_*.log    # Linux/Mac
type logs\trading_bot_*.log    # Windows
```

## Common Symbols to Trade

```
Major Pairs:
- BTCUSDT (Bitcoin)
- ETHUSDT (Ethereum)
- BNBUSDT (Binance Coin)
- SOLUSDT (Solana)
- ADAUSDT (Cardano)

Altcoins:
- XRPUSDT (Ripple)
- DOGEUSDT (Dogecoin)
- LINKUSDT (Chainlink)
- UNIUSDT (Uniswap)
```

## Troubleshooting

### Error: "API Key is invalid"
- Check your API key is correct (no extra spaces)
- Verify API is enabled on Binance Testnet

### Error: "Invalid symbol format"
- Symbol must end with USDT (e.g., BTCUSDT, not just BTC)
- Use uppercase letters

### Error: "Price is required for LIMIT orders"
- Add `--price` parameter
- Example: `--type LIMIT --qty 1.0 --price 45000`

### Connection timeout
- Check internet connection
- Verify testnet URL is accessible
- Try again in a moment

## File Structure

```
trading_bot/
├── bot/
│   ├── __init__.py           # Package init
│   ├── client.py             # API client
│   ├── orders.py             # Order logic
│   ├── validators.py         # Input validation
│   └── logging_config.py     # Logging setup
├── cli.py                    # Main entry point
├── requirements.txt          # Dependencies
├── setup.sh / setup.bat      # Setup scripts
├── README.md                 # Full documentation
├── QUICKSTART.md             # This file
└── .gitignore               # Git ignore rules
```

## Code Structure

```
Flow: User Input → CLI → Validation → Client → Binance API

1. cli.py - Parse command line arguments
2. validators.py - Validate all inputs
3. client.py - Make API calls to Binance
4. orders.py - Format responses
5. logging_config.py - Log everything
```

## API Requests Made

When you run the bot, it makes these API calls:

```
1. GET /fapi/v1/time
   → Check connection to Binance

2. POST /fapi/v1/order
   → Place the actual order
```

## Example Output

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
Order ID:          1234567890
Symbol:            BTCUSDT
Side:              BUY
Type:              MARKET
Original Qty:      0.001
Executed Qty:      0.001
Status:            FILLED
Average Price:     45123.50
Create Time:       1705334732000
============================================================

✓ ORDER PLACED SUCCESSFULLY
```

## Sample Log Entry

```
2024-01-15 14:25:31 - trading_bot - INFO - Placing MARKET BUY order: BTCUSDT qty=0.001
2024-01-15 14:25:32 - trading_bot - INFO - Order placed successfully: 1234567890
```

## Tips

1. **Always use Testnet first** - Never trade with real money until you're sure!
2. **Start with small quantities** - Use 0.001 or 0.01 to test
3. **Check logs after each run** - Important for debugging
4. **Use realistic prices** - Limit orders are more reliable with current market prices
5. **Keep API secrets safe** - Never commit credentials to GitHub

## Need Help?

See README.md for:
- Full API documentation
- Advanced features
- Troubleshooting
- Future enhancements

---

Happy trading! 🚀
