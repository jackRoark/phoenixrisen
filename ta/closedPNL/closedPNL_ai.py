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

# Collect trades
all_trades = []
for trade in trades:
    if not (yesterday_start <= trade['timestamp'] <= yesterday_end):
        continue
    all_trades.append({
        'symbol': trade['symbol'],
        'pos_side': trade['info'].get('posSide', '1'),
        'side': trade['side'],
        'exec_qty': float(trade['info']['execQtyRq']),
        'order_qty': float(trade['info']['orderQtyRq']),
        'price': float(trade['info']['execPriceRp']),
        'fee': float(trade['info']['execFeeRv']),
        'timestamp': trade['timestamp']
    })

# Group by symbol and pos_side
positions = {}
for trade in all_trades:
    key = (trade['symbol'], trade['pos_side'])
    if key not in positions:
        positions[key] = {'buys': [], 'sells': []}
    if trade['side'] == 'buy':
        positions[key]['buys'].append(trade)
    else:
        positions[key]['sells'].append(trade)

# Match positions and calculate PNL
closed_positions = []
for key, data in positions.items():
    symbol, pos_side = key
    buys = sorted(data['buys'], key=lambda x: x['timestamp'])
    sells = sorted(data['sells'], key=lambda x: x['timestamp'])

    buy_idx, sell_idx = 0, 0
    buy_qty_left = sum(b['exec_qty'] for b in buys)
    sell_qty_left = sum(s['exec_qty'] for s in sells)

    while buy_idx < len(buys) and sell_idx < len(sells):
        buy = buys[buy_idx]
        sell = sells[sell_idx]
        matched_qty = min(buy['exec_qty'], sell['exec_qty'])

        if pos_side == '1':  # Long
            base_pnl = (sell['price'] - buy['price']) * matched_qty
            realized_pnl = base_pnl - (buy['fee'] + sell['fee'])
            open_time = buy['timestamp']
            close_time = sell['timestamp']
        else:  # Short
            base_pnl = (buy['price'] - sell['price']) * matched_qty
            realized_pnl = base_pnl - (sell['fee'] + buy['fee'])
            open_time = sell['timestamp']
            close_time = buy['timestamp']

        closed_positions.append({
            'symbol': symbol,
            'pos_side': pos_side,
            'open_time': open_time,
            'close_time': close_time,
            'realized_pnl': realized_pnl
        })

        buy_qty_left -= matched_qty
        sell_qty_left -= matched_qty
        buys[buy_idx]['exec_qty'] -= matched_qty
        sells[sell_idx]['exec_qty'] -= matched_qty

        if buys[buy_idx]['exec_qty'] <= 0:
            buy_idx += 1
        if sells[sell_idx]['exec_qty'] <= 0:
            sell_idx += 1

# Aggregate positions by symbol and pos_side
aggregated_positions = {}
for pos in closed_positions:
    key = (pos['symbol'], pos['pos_side'], pos['open_time'], pos['close_time'])
    if key not in aggregated_positions:
        aggregated_positions[key] = {
            'symbol': pos['symbol'],
            'pos_side': pos['pos_side'],
            'open_time': pos['open_time'],
            'close_time': pos['close_time'],
            'realized_pnl': 0
        }
    aggregated_positions[key]['realized_pnl'] += pos['realized_pnl']

# Convert timestamps and prepare final list
final_positions = list(aggregated_positions.values())
for pos in final_positions:
    pos['open_time'] = datetime.utcfromtimestamp(pos['open_time'] / 1000).isoformat()
    pos['close_time'] = datetime.utcfromtimestamp(pos['close_time'] / 1000).isoformat()

# Print results
counter = 1
for pos in sorted(final_positions, key=lambda x: x['open_time']):
    pos_type = 'Long' if pos['pos_side'] == '1' else 'Short'
    print(f"{counter}: {pos['symbol']} ({pos_type}), Open: {pos['open_time']}, Close: {pos['close_time']}, Realized PNL: {pos['realized_pnl']:.4f} USDT")
    counter += 1

# Report open positions
for key, data in positions.items():
    symbol, pos_side = key
    total_buy_qty = sum(b['exec_qty'] for b in data['buys'])
    total_sell_qty = sum(s['exec_qty'] for s in data['sells'])
    if pos_side == '1' and total_buy_qty > total_sell_qty:
        remaining = total_buy_qty - total_sell_qty
        print(f"Open Long {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(b['timestamp'] for b in data['buys']) / 1000).isoformat()}")
    elif pos_side == '2' and total_sell_qty > total_buy_qty:
        remaining = total_sell_qty - total_buy_qty
        print(f"Open Short {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(s['timestamp'] for s in data['sells']) / 1000).isoformat()}")