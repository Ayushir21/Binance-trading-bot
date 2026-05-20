#!/bin/bash
# Quick Setup Script for Trading Bot

echo "================================"
echo "Trading Bot - Setup Script"
echo "================================"
echo ""

# Check Python version
python_version=$(python --version 2>&1)
echo "✓ $python_version"

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python -m venv venv

# Activate virtual environment (this is for Linux/Mac)
echo "Activating virtual environment..."
if [ -d "venv/bin" ]; then
    source venv/bin/activate
elif [ -d "venv/Scripts" ]; then
    source venv/Scripts/activate
fi

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "================================"
echo "✓ Setup Complete!"
echo "================================"
echo ""
echo "Next steps:"
echo "1. Activate virtual environment:"
echo "   - Linux/Mac: source venv/bin/activate"
echo "   - Windows: venv\\Scripts\\activate"
echo ""
echo "2. Run the bot:"
echo "   python cli.py -k YOUR_API_KEY -s YOUR_SECRET --symbol BTCUSDT --side BUY --type MARKET --qty 0.001"
echo ""
echo "3. Check logs/"
echo "   ls logs/"
echo ""
