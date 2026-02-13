# Binance Futures Testnet Trading Bot

## Overview
This project is a simplified Python trading bot built for Binance Futures Testnet (USDT-M).
It supports placing MARKET and LIMIT orders with proper logging and error handling.

## Features
- Binance Futures Testnet integration
- MARKET and LIMIT order placement
- BUY/SELL support
- CLI-based execution
- Logging of API requests and responses
- CLI arguments implemented using argparse for better UX
- Structured modular design for easy extension
- Future enhancements may include Stop-Limit orders and interactive CLI prompts.


## Setup
1. Clone the repository or unzip the project
2. Install dependencies:
   pip install -r requirements.txt
3. Create a .env file with:
   BINANCE_API_KEY=your_testnet_key
   BINANCE_API_SECRET=your_testnet_secret

## Run
To place an order:
