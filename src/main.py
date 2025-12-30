import argparse
from src.market_orders import place_market
from src.limit_orders import place_limit
from src.advanced.stop_limit import stop_limit
from src.advanced.oco import futures_oco
from src.advanced.twap import twap
from src.advanced.grid_strategy import grid
from src.cancel_order import cancel_order
from src.cancel_all_orders import cancel_all_orders
from src.close_all_positions import close_all_positions
from src.logger import setup_logger


log = setup_logger()


def main():
    parser = argparse.ArgumentParser(
        description="Binance USDT-M Futures Trading Bot (CLI Operator)"
    )

    subparsers = parser.add_subparsers(dest="command")

    # ---------------- MARKET ----------------
    market = subparsers.add_parser("market", help="Place Market Order")
    market.add_argument("symbol")
    market.add_argument("side")
    market.add_argument("quantity", type=float)

    # ---------------- LIMIT ----------------
    limit = subparsers.add_parser("limit", help="Place Limit Order")
    limit.add_argument("symbol")
    limit.add_argument("side")
    limit.add_argument("quantity", type=float)
    limit.add_argument("price", type=float)

    # ---------------- STOP-LIMIT ----------------
    stop = subparsers.add_parser("stop_limit", help="Place Stop-Limit Order")
    stop.add_argument("symbol")
    stop.add_argument("side")
    stop.add_argument("quantity", type=float)
    stop.add_argument("stop_price", type=float)
    stop.add_argument("limit_price", type=float)

    # ---------------- OCO ----------------
    oco = subparsers.add_parser("oco", help="Logical OCO (TP + SL)")
    oco.add_argument("symbol")
    oco.add_argument("side")
    oco.add_argument("quantity", type=float)
    oco.add_argument("tp_price", type=float)
    oco.add_argument("sl_price", type=float)

    # ---------------- TWAP ----------------
    twap_cmd = subparsers.add_parser("twap", help="TWAP Strategy")
    twap_cmd.add_argument("symbol")
    twap_cmd.add_argument("side")
    twap_cmd.add_argument("total_qty", type=float)
    twap_cmd.add_argument("slices", type=int)
    twap_cmd.add_argument("interval", type=int)

    # ---------------- GRID ----------------
    grid_cmd = subparsers.add_parser("grid", help="Grid Trading Strategy")
    grid_cmd.add_argument("symbol")
    grid_cmd.add_argument("lower", type=float)
    grid_cmd.add_argument("upper", type=float)
    grid_cmd.add_argument("grids", type=int)
    grid_cmd.add_argument("quantity", type=float)
      # ---------------- CAncel ----------------
    cancel = subparsers.add_parser("cancel", help="Cancel open order")
    cancel.add_argument("symbol")
    cancel.add_argument("order_id", type=int)
    
      # ---------------- CAncel All ----------------
    cancel_all = subparsers.add_parser("cancel_all", help="Cancel all open orders for a symbol")
    cancel_all.add_argument("symbol")
    
     # ---------------- Close All ----------------
    close_all = subparsers.add_parser("close_all", help="Close ALL open positions")


    args = parser.parse_args()

    try:
        if args.command == "market":
            place_market(args.symbol, args.side, args.quantity)

        elif args.command == "limit":
            place_limit(args.symbol, args.side, args.quantity, args.price)

        elif args.command == "stop_limit":
            stop_limit(
                args.symbol,
                args.side,
                args.quantity,
                args.stop_price,
                args.limit_price,
            )

        elif args.command == "oco":
            futures_oco(
                args.symbol,
                args.side,
                args.quantity,
                args.tp_price,
                args.sl_price,
            )

        elif args.command == "twap":
            twap(
                args.symbol,
                args.side,
                args.total_qty,
                args.slices,
                args.interval,
            )

        elif args.command == "grid":
            grid(
                args.symbol,
                args.lower,
                args.upper,
                args.grids,
                args.quantity,
            )
            
        elif args.command == "cancel":
             cancel_order(args.symbol, args.order_id)
             
        elif args.command == "cancel_all":
             cancel_all_orders(args.symbol)
        
        elif args.command == "close_all":
             close_all_positions()
             
        else:
            parser.print_help()

    except Exception as e:
        log.error(f"Execution failed: {e}")


if __name__ == "__main__":
    main()
