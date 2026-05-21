from .logging_config import logger
import random

# Toggle between real API and mock mode
USE_MOCK = True


def place_order(symbol, side, order_type, quantity, price=None):

    try:

        request_data = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "price": price
        }

        logger.info(f"ORDER REQUEST: {request_data}")

        # MOCK RESPONSE MODE
        if USE_MOCK:

            response = {
                "orderId": random.randint(100000, 999999),
                "symbol": symbol.upper(),
                "side": side.upper(),
                "status": "FILLED" if order_type.upper() == "MARKET" else "NEW",
                "executedQty": quantity,
                "avgPrice": price if price else "Market Price"
            }

            logger.info(f"MOCK RESPONSE: {response}")

            return response

        # REAL BINANCE MODE
        else:

            from .client import client

            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity,
            }

            if order_type.upper() == "LIMIT":

                params["price"] = price
                params["timeInForce"] = "GTC"

            response = client.futures_create_order(**params)

            logger.info(f"REAL RESPONSE: {response}")

            return response

    except Exception as e:

        logger.error(f"ERROR: {str(e)}")

        raise Exception(str(e))