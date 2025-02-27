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
yesterday_start = int((now - timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0).timestamp() * 1000)
yesterday_end = int((now - timedelta(days=1)).replace(hour=23, minute=59, second=59, microsecond=999999).timestamp() * 1000)

trades = exchange.fetch_my_trades(symbol=None, since=yesterday_start, limit=1000)
print("Trades response:", trades[:5])

# Group trades by timestamp and symbol to approximate orders
orders = {}
for trade in trades:
    if not (yesterday_start <= trade['timestamp'] <= yesterday_end):
        continue
    symbol = trade['symbol']
    pos_side = trade['info'].get('posSide', '1')
    side = trade['side']
    timestamp = trade['timestamp']
    qty = float(trade['info']['execQtyRq'])
    price = float(trade['info']['execPriceRp'])
    fee = float(trade['info']['execFeeRv'])

    key = (symbol, pos_side, side, timestamp)
    if key not in orders:
        orders[key] = {'qty': 0, 'total_cost': 0, 'fee': 0, 'trades': []}
    orders[key]['qty'] += qty
    orders[key]['total_cost'] += price * qty  # For average price
    orders[key]['fee'] += fee
    orders[key]['trades'].append(trade)

# Calculate average price for each order
for key, data in orders.items():
    data['avg_price'] = data['total_cost'] / data['qty'] if data['qty'] > 0 else 0

# Match orders into positions
closed_positions = []
open_orders = {'1': [], '2': []}  # '1' for longs, '2' for shorts

for key in sorted(orders.keys(), key=lambda k: k[3]):  # Sort by timestamp
    symbol, pos_side, side, timestamp = key
    order = orders[key]

    if pos_side == '1':  # Long: Buy opens, Sell closes
        if side == 'buy':
            open_orders[pos_side].append(order)
        elif side == 'sell' and open_orders[pos_side]:
            for buy in sorted(open_orders[pos_side], key=lambda x: x['trades'][0]['timestamp']):
                if buy['trades'][0]['symbol'] == symbol and buy['qty'] > 0:
                    matched_qty = min(buy['qty'], order['qty'])
                    base_pnl = (order['avg_price'] - buy['avg_price']) * matched_qty
                    realized_pnl = base_pnl - (buy['fee'] + order['fee'])
                    closed_positions.append({
                        'symbol': symbol,
                        'pos_side': pos_side,
                        'open_time': buy['trades'][0]['timestamp'],
                        'close_time': order['trades'][0]['timestamp'],
                        'realized_pnl': realized_pnl
                    })
                    buy['qty'] -= matched_qty
                    order['qty'] -= matched_qty
                    if buy['qty'] <= 0:
                        open_orders[pos_side].remove(buy)
                    if order['qty'] <= 0:
                        break

    elif pos_side == '2':  # Short: Sell opens, Buy closes
        if side == 'sell':
            open_orders[pos_side].append(order)
        elif side == 'buy' and open_orders[pos_side]:
            for sell in sorted(open_orders[pos_side], key=lambda x: x['trades'][0]['timestamp']):
                if sell['trades'][0]['symbol'] == symbol and sell['qty'] > 0:
                    matched_qty = min(sell['qty'], order['qty'])
                    base_pnl = (sell['avg_price'] - order['avg_price']) * matched_qty
                    realized_pnl = base_pnl - (sell['fee'] + order['fee'])
                    closed_positions.append({
                        'symbol': symbol,
                        'pos_side': pos_side,
                        'open_time': sell['trades'][0]['timestamp'],
                        'close_time': order['trades'][0]['timestamp'],
                        'realized_pnl': realized_pnl
                    })
                    sell['qty'] -= matched_qty
                    order['qty'] -= matched_qty
                    if sell['qty'] <= 0:
                        open_orders[pos_side].remove(sell)
                    if order['qty'] <= 0:
                        break

# Convert timestamps
for pos in closed_positions:
    pos['open_time'] = datetime.utcfromtimestamp(pos['open_time'] / 1000).isoformat()
    pos['close_time'] = datetime.utcfromtimestamp(pos['close_time'] / 1000).isoformat()

# Print results
counter = 1
for pos in closed_positions:
    pos_type = 'Long' if pos['pos_side'] == '1' else 'Short'
    print(f"{counter}: {pos['symbol']} ({pos_type}), Open: {pos['open_time']}, Close: {pos['close_time']}, Realized PNL: {pos['realized_pnl']:.4f} USDT")
    counter += 1

# Report open orders
for pos_side, ords in open_orders.items():
    for order in ords:
        if order['qty'] > 0:
            pos_type = 'Long' if pos_side == '1' else 'Short'
            print(f"Open {pos_type} {order['trades'][0]['symbol']}: {order['qty']} units @ {order['avg_price']:.8f}, Timestamp: {datetime.utcfromtimestamp(order['trades'][0]['timestamp'] / 1000).isoformat()}")