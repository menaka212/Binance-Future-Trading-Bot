import argparse
from rich import print

from bot.validators import validate_order
from bot.orders import place_order

parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

parser.add_argument("--symbol", required=True, help="Trading symbol")
parser.add_argument("--side", required=True, help="BUY or SELL")
parser.add_argument("--type", required=True, help="MARKET or LIMIT")
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:

    validate_order(
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("\n[bold cyan]===== ORDER REQUEST =====[/bold cyan]")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")

    if args.type.upper() == "LIMIT":
        print(f"Price: {args.price}")

    response = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("\n[bold green]===== ORDER RESPONSE =====[/bold green]")

    print(f"Order ID: {response.get('orderId')}")
    print(f"Status: {response.get('status')}")
    print(f"Executed Quantity: {response.get('executedQty')}")
    print(f"Average Price: {response.get('avgPrice', 'N/A')}")

    print("\n[bold green]SUCCESS: Order placed successfully[/bold green]")

except Exception as e:

    print(f"\n[bold red]ERROR: {str(e)}[/bold red]")