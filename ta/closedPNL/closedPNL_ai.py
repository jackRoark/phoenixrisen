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
day_before_yesterday_start = (now - timedelta(days=2)).replace(hour=0, minute=0, second=0, microsecond=0)
yesterday_end = (now - timedelta(days=1)).replace(hour=4, minute=0, second=0, microsecond=0)
start_timestamp = int(day_before_yesterday_start.timestamp() * 1000)
end_timestamp = int(yesterday_end.timestamp() * 1000)

trades = exchange.fetch_my_trades(symbol=None, since=start_timestamp, limit=1000)
print("Total trades fetched:", len(trades))
print("Trades response (first 5):", trades[:5])
if trades:
    print("Earliest trade timestamp:", min(t['timestamp'] for t in trades))
    print("Latest trade timestamp:", max(t['timestamp'] for t in trades))

all_trades = []
for trade in trades:
    if start_timestamp <= trade['timestamp'] <= end_timestamp:
        trade_copy = {
            'symbol': trade['symbol'],
            'pos_side': trade['info'].get('posSide', '1'),
            'side': trade['side'],
            'exec_qty': float(trade['info']['execQtyRq']),
            'price': float(trade['info']['execPriceRp']),
            'fee': float(trade['info']['execFeeRv']),
            'timestamp': trade['timestamp']
        }
        all_trades.append(trade_copy)
print("Collected trades:", len(all_trades), "trades")
if all_trades:
    print("First few collected trades:", all_trades[:5])

positions = {}
for trade in all_trades:
    key = (trade['symbol'], trade['pos_side'])
    if key not in positions:
        positions[key] = {'buys': [], 'sells': []}
    if trade['side'] == 'buy':
        positions[key]['buys'].append(trade)
    else:
        positions[key]['sells'].append(trade)

print("Positions grouped:", len(positions), "symbol/pos_side pairs")
for key, data in positions.items():
    print(f"{key}: {len(data['buys'])} buys, {len(data['sells'])} sells")

closed_positions = []
for key, data in positions.items():
    symbol, pos_side = key
    buys = sorted(data['buys'], key=lambda x: x['timestamp'])
    sells = sorted(data['sells'], key=lambda x: x['timestamp'])
    total_buy_qty = sum(t['exec_qty'] for t in buys)
    total_sell_qty = sum(t['exec_qty'] for t in sells')
    buy_idx, sell_idx = 0, 0

    if total_buy_qty != total_sell_qty:
        continue  # Skip unmatched quantities

    # Group opening trades by timestamp gaps (>1s) to detect multiple orders
    open_trades = sells if pos_side == '2' else buys
    close_trades = buys if pos_side == '2' else sells
    open_groups = []
    current_group = []
    last_ts = open_trades[0]['timestamp'] if open_trades else 0
    for trade in open_trades:
        if trade['timestamp'] - last_ts > 1000:  # New order if gap > 1s
            if current_group:
                open_groups.append(current_group)
            current_group = [trade]
        else:
            current_group.append(trade)
        last_ts = trade['timestamp']
    if current_group:
        open_groups.append(current_group)

    # Process each group as a separate position
    for group in open_groups:
        open_qty = sum(t['exec_qty'] for t in group)
        close_qty_acc = 0
        close_group = []
        while buy_idx < len(close_trades) and close_qty_acc < open_qty:
            close_group.append(close_trades[buy_idx].copy())
            close_qty_acc += close_trades[buy_idx]['exec_qty']
            buy_idx += 1 if pos_side == '2' else sell_idx + 1
            if pos_side == '1':
                sell_idx += 1
            else:
                buy_idx += 1

        matched_qty = min(open_qty, close_qty_acc)
        open_avg = sum(t['price'] * t['exec_qty'] for t in group) / open_qty
        close_avg = sum(t['price'] * t['exec_qty'] for t in close_group) / close_qty_acc
        total_fee = sum(t['fee'] * (matched_qty / open_qty) for t in group) + \
                    sum(t['fee'] * (matched_qty / close_qty_acc) for t in close_group)
        if pos_side == '1':
            pnl = (close_avg - open_avg) * matched_qty - total_fee
        else:
            pnl = (open_avg - close_avg) * matched_qty - total_fee
        closed_positions.append({
            'symbol': symbol,
            'pos_side': pos_side,
            'open_time': min(t['timestamp'] for t in group),
            'close_time': max(t['timestamp'] for t in close_group),
            'realized_pnl': pnl
        })
        total_buy_qty -= matched_qty if pos_side == '2' else 0
        total_sell_qty -= matched_qty if pos_side == '1' else 0

print("Closed positions:", len(closed_positions))
if closed_positions:
    print("First few closed positions:", closed_positions[:5])

for pos in closed_positions:
    pos['open_time'] = datetime.utcfromtimestamp(pos['open_time'] / 1000).isoformat()
    pos['close_time'] = datetime.utcfromtimestamp(pos['close_time'] / 1000).isoformat()

counter = 1
for pos in sorted(closed_positions, key=lambda x: x['open_time']):
    pos_type = 'Long' if pos['pos_side'] == '1' else 'Short'
    print(f"{counter}: {pos['symbol']} ({pos_type}), Open: {pos['open_time']}, Close: {pos['close_time']}, Realized PNL: {pos['realized_pnl']:.4f} USDT")
    counter += 1

for key, data in positions.items():
    symbol, pos_side = key
    total_buy_qty = sum(t['exec_qty'] for t in data['buys'])
    total_sell_qty = sum(t['exec_qty'] for t in data['sells'])
    if pos_side == '1' and total_buy_qty > total_sell_qty:
        remaining = total_buy_qty - total_sell_qty
        print(f"Open Long {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(t['timestamp'] for t in data['buys']) / 1000).isoformat()}")
    elif pos_side == '2' and total_sell_qty > total_buy_qty:
        remaining = total_sell_qty - total_buy_qty
        print(f"Open Short {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(t['timestamp'] for t in data['sells']) / 1000).isoformat()}")