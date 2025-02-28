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
skipped_trades = []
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
    else:
        skipped_trades.append(trade)
print("Collected trades:", len(all_trades), "trades")
if all_trades:
    print("First few collected trades:", all_trades[:5])
print("Skipped trades:", len(skipped_trades))

positions = {}
for trade in all_trades:
    key = (trade['symbol'], trade['pos_side'])
    if key not in positions:
        positions[key] = {'buys': {}, 'sells': {}}
    target = positions[key]['buys'] if trade['side'] == 'buy' else positions[key]['sells']
    ts = trade['timestamp']
    if ts not in target:
        target[ts] = []
    target[ts].append(trade)

print("Positions grouped:", len(positions), "symbol/pos_side pairs")
for key, data in positions.items():
    print(f"{key}: {len(data['buys'])} buy timestamps, {len(data['sells'])} sell timestamps")

closed_positions = []
for key, data in positions.items():
    symbol, pos_side = key
    buy_times = sorted(data['buys'].keys())
    sell_times = sorted(data['sells'].keys())
    buy_idx, sell_idx = 0, 0

    while buy_idx < len(buy_times) and sell_idx < len(sell_times):
        if pos_side == '1':  # Long
            buy_ts = buy_times[buy_idx]
            buy_trades = data['buys'][buy_ts]
            buy_qty = sum(t['exec_qty'] for t in buy_trades)
            sell_qty_acc = 0
            sell_trades = []
            while sell_idx < len(sell_times) and sell_qty_acc < buy_qty:
                sell_ts = sell_times[sell_idx]
                for t in data['sells'][sell_ts]:
                    sell_trades.append(t.copy())
                    sell_qty_acc += t['exec_qty']
                sell_idx += 1
            matched_qty = min(buy_qty, sell_qty_acc)
            buy_avg = sum(t['price'] * t['exec_qty'] for t in buy_trades) / buy_qty
            sell_avg = sum(t['price'] * t['exec_qty'] for t in sell_trades) / sell_qty_acc
            total_fee = sum(t['fee'] for t in buy_trades) + sum(t['fee'] for t in sell_trades[:len(data['sells'][sell_times[sell_idx-1]])])
            pnl = (sell_avg - buy_avg) * matched_qty - total_fee
            closed_positions.append({
                'symbol': symbol,
                'pos_side': pos_side,
                'open_time': buy_ts,
                'close_time': max(t['timestamp'] for t in sell_trades),
                'realized_pnl': pnl
            })
            buy_idx += 1

        else:  # Short
            sell_ts = sell_times[sell_idx]
            sell_trades = data['sells'][sell_ts]
            sell_qty = sum(t['exec_qty'] for t in sell_trades)
            buy_qty_acc = 0
            buy_trades = []
            while buy_idx < len(buy_times) and buy_qty_acc < sell_qty:
                buy_ts = buy_times[buy_idx]
                for t in data['buys'][buy_ts]:
                    buy_trades.append(t.copy())
                    buy_qty_acc += t['exec_qty']
                buy_idx += 1
            matched_qty = min(sell_qty, buy_qty_acc)
            sell_avg = sum(t['price'] * t['exec_qty'] for t in sell_trades) / sell_qty
            buy_avg = sum(t['price'] * t['exec_qty'] for t in buy_trades) / buy_qty_acc
            total_fee = sum(t['fee'] for t in sell_trades) + sum(t['fee'] for t in buy_trades[:len(data['buys'][buy_times[buy_idx-1]])])
            pnl = (sell_avg - buy_avg) * matched_qty - total_fee
            closed_positions.append({
                'symbol': symbol,
                'pos_side': pos_side,
                'open_time': sell_ts,
                'close_time': max(t['timestamp'] for t in buy_trades),
                'realized_pnl': pnl
            })
            sell_idx += 1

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
    total_buy_qty = sum(sum(t['exec_qty'] for t in trades) for ts, trades in data['buys'].items())
    total_sell_qty = sum(sum(t['exec_qty'] for t in trades) for ts, trades in data['sells'].items())
    if pos_side == '1' and total_buy_qty > total_sell_qty:
        remaining = total_buy_qty - total_sell_qty
        print(f"Open Long {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(ts for ts in data['buys']) / 1000).isoformat()}")
    elif pos_side == '2' and total_sell_qty > total_buy_qty:
        remaining = total_sell_qty - total_buy_qty
        print(f"Open Short {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(ts for ts in data['sells']) / 1000).isoformat()}")