from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime, timedelta

thisSubAcct = 'five'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

now = datetime.utcnow()
start_date = datetime(2025, 2, 25, 0, 0, 0, 0)
start_timestamp = int(start_date.timestamp() * 1000)
end_timestamp = int(now.timestamp() * 1000)

# Fetch trades
trades = exchange.fetch_my_trades(symbol=None, since=start_timestamp, limit=1000)
print("Total trades fetched:", len(trades))
print("Trades response (first 5):", trades[:5])

# Fetch closed orders
closed_orders = exchange.fetchClosedOrders(symbol=None, since=start_timestamp, limit=1000)
print("Total closed orders fetched:", len(closed_orders))
print("Closed orders response (first 5):", closed_orders[:5])

# Filter for OP and ZEC
symbols = ['OP/USDT:USDT', 'ZEC/USDT:USDT']
filtered_trades = [t for t in trades if t['symbol'] in symbols and start_timestamp <= t['timestamp'] <= end_timestamp]
filtered_orders = [o for o in closed_orders if o['symbol'] in symbols and start_timestamp <= o['timestamp'] <= end_timestamp]

# Process trades
trade_positions = {}
for trade in filtered_trades:
    symbol = trade['symbol'].split('/')[0]  # Strip "USDT:USDT"
    pos_side = trade['info'].get('posSide', '1')
    key = (symbol, pos_side)
    if key not in trade_positions:
        trade_positions[key] = {'opens': [], 'closes': []}
    if pos_side == '2':  # Short
        if trade['side'] == '2' and trade['ord_type'] == '1':  # Open Short
            trade_positions[key]['opens'].append(trade)
        elif trade['side'] == '1' and trade['ord_type'] in ['2', '3']:  # Close Short
            trade_positions[key]['closes'].append(trade)

# Process orders
order_positions = {}
for order in filtered_orders:
    symbol = order['symbol'].split('/')[0]
    pos_side = order['info'].get('posSide', '1')
    key = (symbol, pos_side)
    if key not in order_positions:
        order_positions[key] = {'opens': [], 'closes': []}
    if pos_side == '2':  # Short
        if order['side'] == 'sell' and order['type'] == 'market':  # Open Short
            order_positions[key]['opens'].append(order)
        elif order['side'] == 'buy' and order['type'] in ['limit', 'stop']:  # Close Short
            order_positions[key]['closes'].append(order)

# Calculate positions and PNL
results = []
for key in order_positions:
    symbol, pos_side = key
    opens = sorted(order_positions[key]['opens'], key=lambda x: x['timestamp'])
    closes = sorted(order_positions[key]['closes'], key=lambda x: x['timestamp'])
    
    if not opens or not closes:
        continue

    open_idx, close_idx = 0, 0
    while open_idx < len(opens):
        open_order = opens[open_idx]
        order_size = float(open_order['amount'])  # Order size from fetchClosedOrders
        close_order = closes[close_idx] if close_idx < len(closes) else None
        
        if not close_order or float(close_order['amount']) != order_size:
            break  # Mismatch or no close

        # Match with trade executions for PNL
        open_trades = [t for t in trade_positions.get(key, {'opens': []})['opens'] if t['timestamp'] == open_order['timestamp']]
        close_trades = [t for t in trade_positions.get(key, {'closes': []})['closes'] if t['timestamp'] == close_order['timestamp']]
        
        if open_trades and close_trades:
            open_qty = sum(t['exec_qty'] for t in open_trades)
            close_qty = sum(t['exec_qty'] for t in close_trades)
            if open_qty == close_qty == order_size:
                open_avg = sum(t['price'] * t['exec_qty'] for t in open_trades) / open_qty
                close_avg = sum(t['price'] * t['exec_qty'] for t in close_trades) / close_qty
                total_fee = sum(t['fee'] for t in open_trades) + sum(t['fee'] for t in close_trades)
                pnl = (open_avg - close_avg) * order_size - total_fee  # Short: Sell - Buy
                results.append({
                    'symbol': symbol,
                    'order_size': order_size,
                    'pnl': pnl
                })
        open_idx += 1
        close_idx += 1

# Output results
print("\nResults:")
for result in results:
    print(f"{result['symbol']}: Order Size: {result['order_size']}, PNL: {result['pnl']:.4f}")