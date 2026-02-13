import argparse
from bot.client import get_testnet_client
from bot.orders import place_market_order, place_limit_order
from bot.logging_config import setup_logger

def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading symbol e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    client = get_testnet_client()

    print("Order Request Summary:")
    print(vars(args))

    if args.type == "MARKET":
        order = place_market_order(
            client, args.symbol, args.side, args.quantity
        )
    else:
        if args.price is None:
            raise ValueError("Price is required for LIMIT order")
        order = place_limit_order(
            client, args.symbol, args.side, args.quantity, args.price
        )

    print("Order Response:")
    print(order)
    print("Order execution completed")

if __name__ == "__main__":
    main()
