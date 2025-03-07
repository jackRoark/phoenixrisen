from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime, timedelta

# Set up exchange
thisSubAcct = 'five'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

# Define time range
start_date = datetime(2025, 2, 25, 0, 0, 0, 0)
end_date = datetime(2025, 2, 28, 23, 59, 59)
start_timestamp = int(start_date.timestamp() * 1000)
end_timestamp = int(end_date.timestamp() * 1000)

# Fetch trades
trades = exchange.fetch_my_trades(symbol=None, since=start_timestamp, limit=1000)
print("Total trades fetched:", len(trades))

# Fetch closed orders
params_fetchedClosedOrders = {
    'currency': 'USDT',
    'ordStatus': '',
    'ordType': '',
    'start': start_timestamp,
    'offset': 0,
    'limit': 200
}
closed_orders = exchange.fetchClosedOrders(params=params_fetchedClosedOrders)
print("Total closed orders fetched:", len(closed_orders))

# Process orders and calculate PNL
positions = {}
results = []
skipped_orders = 0

for symbol in set(order['symbol'] for order in closed_orders):
    positions[symbol] = {
        "current_open_qty": 0,
        "position_opens": [],
        "position_closes": [],
        "position_type": None
    }
    sorted_orders = sorted([o for o in closed_orders if o['symbol'] == symbol], key=lambda x: x['timestamp'])

    for order in sorted_orders:
        if order['filled'] is None:
            skipped_orders += 1
            print(f"Skipping order for {symbol} - 'filled' is None: {order}")
            continue

        qty = float(order['filled'])
        ord_type = order['info'].get('ordType', '')

        pos = positions[symbol]

        # If no position is open, determine type based on first opening order
        if pos["position_type"] is None:
            if ord_type == '1':
                if order['side'] == 'buy':
                    pos["position_type"] = 'Long'
                elif order['side'] == 'sell':
                    pos["position_type"] = 'Short'
                else:
                    continue  # Skip if side is invalid for opening
                pos["position_opens"].append(order)
                pos["current_open_qty"] += qty
        else:
            # Add to existing position
            if ord_type == '1' and (
                (pos["position_type"] == 'Long' and order['side'] == 'buy') or
                (pos["position_type"] == 'Short' and order['side'] == 'sell')
            ):
                pos["position_opens"].append(order)
                pos["current_open_qty"] += qty
            # Close position
            elif ord_type in ['2', '3'] and (
                (pos["position_type"] == 'Long' and order['side'] == 'sell') or
                (pos["position_type"] == 'Short' and order['side'] == 'buy')
            ):
                pos["position_closes"].append(order)
                pos["current_open_qty"] -= qty
                if pos["current_open_qty"] <= 0:
                    total_open_qty = sum(float(o['filled']) for o in pos["position_opens"])
                    total_close_qty = sum(float(c['filled']) for c in pos["position_closes"])

                    if total_open_qty == total_close_qty and total_open_qty > 0:
                        # Match trades based on position type
                        if pos["position_type"] == 'Long':
                            open_trades = [t for t in trades if t['symbol'] == symbol and t['side'] == 'buy' and
                                           any(abs(t['timestamp'] - o['timestamp']) < 1000 for o in pos["position_opens"])]
                            close_trades = [t for t in trades if t['symbol'] == symbol and t['side'] == 'sell' and
                                            any(abs(t['timestamp'] - c['timestamp']) < 1000 for c in pos["position_closes"])]
                        else:  # Short
                            open_trades = [t for t in trades if t['symbol'] == symbol and t['side'] == 'sell' and
                                           any(abs(t['timestamp'] - o['timestamp']) < 1000 for o in pos["position_opens"])]
                            close_trades = [t for t in trades if t['symbol'] == symbol and t['side'] == 'buy' and
                                            any(abs(t['timestamp'] - c['timestamp']) < 1000 for c in pos["position_closes"])]

                        if open_trades and close_trades:
                            open_avg = sum(float(t['price']) * float(t['amount']) for t in open_trades) / total_open_qty
                            close_avg = sum(float(t['price']) * float(t['amount']) for t in close_trades) / total_close_qty
                            total_fee = (sum(float(t['fee']['cost']) for t in open_trades if t['fee']) +
                                         sum(float(t['fee']['cost']) for t in close_trades if t['fee']))

                            # Calculate PNL based on position type
                            if pos["position_type"] == 'Long':
                                gross_pnl = (close_avg - open_avg) * total_open_qty
                            else:  # Short
                                gross_pnl = (open_avg - close_avg) * total_open_qty

                            pnl = gross_pnl - total_fee
                            results.append({
                                'symbol': symbol,
                                'position_type': pos["position_type"],
                                'order_size': total_open_qty,
                                'pnl': pnl,
                                'open_time': min(datetime.fromtimestamp(o['timestamp'] / 1000) for o in pos["position_opens"]),
                                'close_time': max(datetime.fromtimestamp(c['timestamp'] / 1000) for c in pos["position_closes"])
                            })

                    # Reset position for next potential position
                    pos["position_opens"] = []
                    pos["position_closes"] = []
                    pos["current_open_qty"] = 0
                    pos["position_type"] = None

# Output results in requested format
print("\nResults:")
counter = 1
for result in results:
    print(f"{counter}: {result['symbol']} ({result['position_type']}), "
          f"Open: {result['open_time']}, Close: {result['close_time']}, "
          f"Realized PNL: {result['pnl']:.5f} USDT")
    counter += 1

print(f"\nTotal positions closed: {len(results)}")
print(f"Skipped orders due to None 'filled': {skipped_orders}")