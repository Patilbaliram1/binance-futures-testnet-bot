import logging
from binance.exceptions import BinanceAPIException, BinanceOrderException

def place_market_order(client, symbol, side, quantity):
    try:
        logging.info(f"Placing MARKET order | {symbol} | {side} | qty={quantity}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logging.info(f"MARKET order response: {order}")
        return order

    except BinanceAPIException as e:
        logging.error(f"Binance API error: {e.message}")
        raise Exception(e.message)

    except BinanceOrderException as e:
        logging.error(f"Order error: {e.message}")
        raise Exception(e.message)
    
def place_limit_order(client, symbol, side, quantity, price):
    try:
        logging.info(
            f"Placing LIMIT order | {symbol} | {side} | qty={quantity} | price={price}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logging.info(f"LIMIT order response: {order}")
        return order

    except BinanceAPIException as e:
        logging.error(f"Binance API error: {e.message}")
        raise Exception(e.message)

    except BinanceOrderException as e:
        logging.error(f"Order error: {e.message}")
        raise Exception(e.message)
