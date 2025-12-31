import argparse
import sys
import os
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

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

log = setup_logger()


def get_float_input(prompt):
    """Helper to get validated float input"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_int_input(prompt):
    """Helper to get validated integer input"""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def interactive_mode():
    """Run bot in interactive mode"""
    print("\n" + "="*50)
    print("BINANCE USDT-M FUTURES TRADING BOT")
    print("="*50)
    
    while True:
        print("\n--- MAIN MENU ---")
        print("1. Market Order")
        print("2. Limit Order")
        print("3. Stop-Limit Order")
        print("4. OCO (Take Profit + Stop Loss)")
        print("5. TWAP Strategy")
        print("6. Grid Trading Strategy")
        print("7. Cancel Order")
        print("8. Cancel All Orders")
        print("9. Close All Positions")
        print("0. Exit")
        
        choice = input("\nSelect an option (0-9): ").strip()
        
        try:
            if choice == "1":
                # Market Order
                print("\n--- MARKET ORDER ---")
                symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
                side = input("Side (BUY/SELL): ").strip().upper()
                quantity = get_float_input("Quantity: ")
                place_market(symbol, side, quantity)
                
            elif choice == "2":
                # Limit Order
                print("\n--- LIMIT ORDER ---")
                symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
                side = input("Side (BUY/SELL): ").strip().upper()
                quantity = get_float_input("Quantity: ")
                price = get_float_input("Price: ")
                place_limit(symbol, side, quantity, price)
                
            elif choice == "3":
                # Stop-Limit Order
                print("\n--- STOP-LIMIT ORDER ---")
                symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
                side = input("Side (BUY/SELL): ").strip().upper()
                quantity = get_float_input("Quantity: ")
                stop_price = get_float_input("Stop Price: ")
                limit_price = get_float_input("Limit Price: ")
                stop_limit(symbol, side, quantity, stop_price, limit_price)
                
            elif choice == "4":
                # OCO
                print("\n--- OCO ORDER ---")
                symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
                side = input("Side (BUY/SELL): ").strip().upper()
                quantity = get_float_input("Quantity: ")
                tp_price = get_float_input("Take Profit Price: ")
                sl_price = get_float_input("Stop Loss Price: ")
                futures_oco(symbol, side, quantity, tp_price, sl_price)
                
            elif choice == "5":
                # TWAP
                print("\n--- TWAP STRATEGY ---")
                symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
                side = input("Side (BUY/SELL): ").strip().upper()
                total_qty = get_float_input("Total Quantity: ")
                slices = get_int_input("Number of Slices: ")
                interval = get_int_input("Interval (seconds): ")
                twap(symbol, side, total_qty, slices, interval)
                
            elif choice == "6":
                # Grid
                print("\n--- GRID TRADING ---")
                symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
                lower = get_float_input("Lower Price: ")
                upper = get_float_input("Upper Price: ")
                grids = get_int_input("Number of Grids: ")
                quantity = get_float_input("Quantity per Grid: ")
                grid(symbol, lower, upper, grids, quantity)
                
            elif choice == "7":
                # Cancel Order
                print("\n--- CANCEL ORDER ---")
                symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
                order_id = get_int_input("Order ID: ")
                cancel_order(symbol, order_id)
                
            elif choice == "8":
                # Cancel All Orders
                print("\n--- CANCEL ALL ORDERS ---")
                symbol = input("Symbol (e.g., BTCUSDT): ").strip().upper()
                confirm = input(f"Cancel ALL orders for {symbol}? (yes/no): ").strip().lower()
                if confirm == "yes":
                    cancel_all_orders(symbol)
                else:
                    print("Cancelled.")
                    
            elif choice == "9":
                # Close All Positions
                print("\n--- CLOSE ALL POSITIONS ---")
                confirm = input("Close ALL positions? This cannot be undone! (yes/no): ").strip().lower()
                if confirm == "yes":
                    close_all_positions()
                else:
                    print("Cancelled.")
                    
            elif choice == "0":
                print("\nExiting... Goodbye!")
                break
                
            else:
                print("Invalid option. Please select 0-9.")
                
        except Exception as e:
            log.error(f"Execution failed: {e}")
            print(f"Error: {e}")
        
        input("\nPress Enter to continue...")


def main():
    parser = argparse.ArgumentParser(
        description="Binance USDT-M Futures Trading Bot (CLI Operator)"
    )
    
    parser.add_argument(
        "-i", "--interactive",
        action="store_true",
        help="Run in interactive mode"
    )

    subparsers = parser.add_subparsers(dest="command")

    # ---------------- MARKET ----------------
    market = subparsers.add_parser("market", help="Place Market Order")
    market.add_argument("symbol", nargs="?")
    market.add_argument("side", nargs="?")
    market.add_argument("quantity", type=float, nargs="?")

    # ---------------- LIMIT ----------------
    limit = subparsers.add_parser("limit", help="Place Limit Order")
    limit.add_argument("symbol", nargs="?")
    limit.add_argument("side", nargs="?")
    limit.add_argument("quantity", type=float, nargs="?")
    limit.add_argument("price", type=float, nargs="?")

    # ---------------- STOP-LIMIT ----------------
    stop = subparsers.add_parser("stop_limit", help="Place Stop-Limit Order")
    stop.add_argument("symbol", nargs="?")
    stop.add_argument("side", nargs="?")
    stop.add_argument("quantity", type=float, nargs="?")
    stop.add_argument("stop_price", type=float, nargs="?")
    stop.add_argument("limit_price", type=float, nargs="?")

    # ---------------- OCO ----------------
    oco = subparsers.add_parser("oco", help="Logical OCO (TP + SL)")
    oco.add_argument("symbol", nargs="?")
    oco.add_argument("side", nargs="?")
    oco.add_argument("quantity", type=float, nargs="?")
    oco.add_argument("tp_price", type=float, nargs="?")
    oco.add_argument("sl_price", type=float, nargs="?")

    # ---------------- TWAP ----------------
    twap_cmd = subparsers.add_parser("twap", help="TWAP Strategy")
    twap_cmd.add_argument("symbol", nargs="?")
    twap_cmd.add_argument("side", nargs="?")
    twap_cmd.add_argument("total_qty", type=float, nargs="?")
    twap_cmd.add_argument("slices", type=int, nargs="?")
    twap_cmd.add_argument("interval", type=int, nargs="?")

    # ---------------- GRID ----------------
    grid_cmd = subparsers.add_parser("grid", help="Grid Trading Strategy")
    grid_cmd.add_argument("symbol", nargs="?")
    grid_cmd.add_argument("lower", type=float, nargs="?")
    grid_cmd.add_argument("upper", type=float, nargs="?")
    grid_cmd.add_argument("grids", type=int, nargs="?")
    grid_cmd.add_argument("quantity", type=float, nargs="?")
    
    # ---------------- CANCEL ----------------
    cancel = subparsers.add_parser("cancel", help="Cancel open order")
    cancel.add_argument("symbol", nargs="?")
    cancel.add_argument("order_id", type=int, nargs="?")
    
    # ---------------- CANCEL ALL ----------------
    cancel_all = subparsers.add_parser("cancel_all", help="Cancel all open orders for a symbol")
    cancel_all.add_argument("symbol", nargs="?")
    
    # ---------------- CLOSE ALL ----------------
    close_all = subparsers.add_parser("close_all", help="Close ALL open positions")

    args = parser.parse_args()

    # Run interactive mode if flag is set or no command provided
    if args.interactive or args.command is None:
        interactive_mode()
        return

    try:
        # Prompt for missing arguments
        if args.command == "market":
            symbol = args.symbol or input("Symbol (e.g., BTCUSDT): ").strip().upper()
            side = args.side or input("Side (BUY/SELL): ").strip().upper()
            quantity = args.quantity if args.quantity is not None else get_float_input("Quantity: ")
            place_market(symbol, side, quantity)

        elif args.command == "limit":
            symbol = args.symbol or input("Symbol: ").strip().upper()
            side = args.side or input("Side (BUY/SELL): ").strip().upper()
            quantity = args.quantity if args.quantity is not None else get_float_input("Quantity: ")
            price = args.price if args.price is not None else get_float_input("Price: ")
            place_limit(symbol, side, quantity, price)

        elif args.command == "stop_limit":
            symbol = args.symbol or input("Symbol: ").strip().upper()
            side = args.side or input("Side (BUY/SELL): ").strip().upper()
            quantity = args.quantity if args.quantity is not None else get_float_input("Quantity: ")
            stop_price = args.stop_price if args.stop_price is not None else get_float_input("Stop Price: ")
            limit_price = args.limit_price if args.limit_price is not None else get_float_input("Limit Price: ")
            stop_limit(symbol, side, quantity, stop_price, limit_price)

        elif args.command == "oco":
            symbol = args.symbol or input("Symbol: ").strip().upper()
            side = args.side or input("Side (BUY/SELL): ").strip().upper()
            quantity = args.quantity if args.quantity is not None else get_float_input("Quantity: ")
            tp_price = args.tp_price if args.tp_price is not None else get_float_input("Take Profit Price: ")
            sl_price = args.sl_price if args.sl_price is not None else get_float_input("Stop Loss Price: ")
            futures_oco(symbol, side, quantity, tp_price, sl_price)

        elif args.command == "twap":
            symbol = args.symbol or input("Symbol: ").strip().upper()
            side = args.side or input("Side (BUY/SELL): ").strip().upper()
            total_qty = args.total_qty if args.total_qty is not None else get_float_input("Total Quantity: ")
            slices = args.slices if args.slices is not None else get_int_input("Slices: ")
            interval = args.interval if args.interval is not None else get_int_input("Interval (seconds): ")
            twap(symbol, side, total_qty, slices, interval)

        elif args.command == "grid":
            symbol = args.symbol or input("Symbol: ").strip().upper()
            lower = args.lower if args.lower is not None else get_float_input("Lower Price: ")
            upper = args.upper if args.upper is not None else get_float_input("Upper Price: ")
            grids = args.grids if args.grids is not None else get_int_input("Number of Grids: ")
            quantity = args.quantity if args.quantity is not None else get_float_input("Quantity per Grid: ")
            grid(symbol, lower, upper, grids, quantity)
            
        elif args.command == "cancel":
            symbol = args.symbol or input("Symbol: ").strip().upper()
            order_id = args.order_id if args.order_id is not None else get_int_input("Order ID: ")
            cancel_order(symbol, order_id)
             
        elif args.command == "cancel_all":
            symbol = args.symbol or input("Symbol: ").strip().upper()
            cancel_all_orders(symbol)
        
        elif args.command == "close_all":
            close_all_positions()
             
        else:
            parser.print_help()

    except Exception as e:
        log.error(f"Execution failed: {e}")


if __name__ == "__main__":
    main()