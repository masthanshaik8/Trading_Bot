# Binance Futures Testnet Trading Bot

## Setup
1. Clone repo
2. Install dependencies:
   pip install -r requirements.txt
3. Create .env file with API keys

## Run

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Features
- Market & Limit Orders
- BUY / SELL support
- CLI interface
- Logging to file
- Error handling & validation

## Assumptions
- Using Binance Futures Testnet
- API keys are valid
  
