import argparse
from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        # Validation
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.type, args.price)

        # Initialize
        client = BinanceFuturesClient().get_client()
        order_service = OrderService(client)

        # Print request summary
        print("\n=== ORDER REQUEST ===")
        print(vars(args))

        # Place order
        result = order_service.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        # Output result
        print("\n=== ORDER RESPONSE ===")
        print(result)

        if "error" in result:
            print("\n Order Failed")
        else:
            print("\n Order Successful")

    except Exception as e:
        print(f"\n Error: {str(e)}")

if __name__ == "__main__":
    main()