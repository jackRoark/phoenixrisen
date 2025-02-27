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
    buy_qty_acc, sell_qty_acc = 0, 0
    buy_trades, sell_trades = [], []

    while buy_idx < len(buys) and sell_idx < len(sells):
        if pos_side == '1':  # Long
            # Accumulate buys until enough to match a sell
            while buy_idx < len(buys) and buy_qty_acc < sell_qty_acc + sells[sell_idx]['exec_qty']:
                buy_trades.append(buys[buy_idx])
                buy_qty_acc += buys[buy_idx]['exec_qty']
                buy_idx += 1
            if buy_qty_acc >= sells[sell_idx]['exec_qty']:
                sell_trades.append(sells[sell_idx])
                sell_qty_acc += sells[sell_idx]['exec_qty']
                matched_qty = sells[sell_idx]['exec_qty']
                buy_avg = sum(t['price'] * t['exec_qty'] for t in buy_trades) / buy_qty_acc
                sell_avg = sells[sell_idx]['price']
                total_fee = sum(t['fee'] for t in buy_trades) * (matched_qty / buy_qty_acc) + sells[sell_idx]['fee']
                pnl = (sell_avg - buy_avg) * matched_qty - total_fee
                closed_positions.append({
                    'symbol': symbol,
                    'pos_side': pos_side,
                    'open_time': min(t['timestamp'] for t in buy_trades),
                    'close_time': sells[sell_idx]['timestamp'],
                    'realized_pnl': pnl
                })
                buy_qty_acc -= matched_qty
                sell_idx += 1
                buy_trades = [t for t in buy_trades if t['exec_qty'] > 0]
                for t in buy_trades:
                    t['exec_qty'] -= matched_qty * (t['exec_qty'] / sum(b['exec_qty'] for b in buy_trades if b['exec_qty'] > 0))

        else:  # Short
            # Accumulate sells until enough to match a buy
            while sell_idx < len(sells) and sell_qty_acc < buy_qty_acc + buys[buy_idx]['exec_qty']:
                sell_trades.append(sells[sell_idx])
                sell_qty_acc += sells[sell_idx]['exec_qty']
                sell_idx += 1
            if sell_qty_acc >= buys[buy_idx]['exec_qty']:
                buy_trades.append(buys[buy_idx])
                buy_qty_acc += buys[buy_idx]['exec_qty']
                matched_qty = buys[buy_idx]['exec_qty']
                sell_avg = sum(t['price'] * t['exec_qty'] for t in sell_trades) / sell_qty_acc
                buy_avg = buys[buy_idx]['price']
                total_fee = sum(t['fee'] for t in sell_trades) * (matched_qty / sell_qty_acc) + buys[buy_idx]['fee']
                pnl = (sell_avg - buy_avg) * matched_qty - total_fee
                closed_positions.append({
                    'symbol': symbol,
                    'pos_side': pos_side,
                    'open_time': min(t['timestamp'] for t in sell_trades),
                    'close_time': buys[buy_idx]['timestamp'],
                    'realized_pnl': pnl
                })
                sell_qty_acc -= matched_qty
                buy_idx += 1
                sell_trades = [t for t in sell_trades if t['exec_qty'] > 0]
                for t in sell_trades:
                    t['exec_qty'] -= matched_qty * (t['exec_qty'] / sum(s['exec_qty'] for s in sell_trades if s['exec_qty'] > 0))

# Convert timestamps
for pos in closed_positions:
    pos['open_time'] = datetime.utcfromtimestamp(pos['open_time'] / 1000).isoformat()
    pos['close_time'] = datetime.utcfromtimestamp(pos['close_time'] / 1000).isoformat()

# Print results
counter = 1
for pos in sorted(closed_positions, key=lambda x: x['open_time']):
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