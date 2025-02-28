from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime, timedelta

thisSubAcct = 'five'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

# Define dynamic range: Day before yesterday 00:00:00 UTC to yesterday 04:00:00 UTC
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

# Collect trades within filter range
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
if skipped_trades:
    print("First few skipped trades:", skipped_trades[:5])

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
print("Positions grouped:", len(positions), "symbol/pos_side pairs")
for key, data in positions.items():
    print(f"{key}: {len(data['buys'])} buys, {len(data['sells'])} sells")

# Match positions and calculate PNL
closed_positions = []
for key, data in positions.items():
    symbol, pos_side = key
    buys = sorted(data['buys'], key=lambda x: x['timestamp'])
    sells = sorted(data['sells'], key=lambda x: x['timestamp'])

    buy_idx, sell_idx = 0, 0
    while buy_idx < len(buys) and sell_idx < len(sells):
        buy_trades, sell_trades = [], []
        buy_qty_acc, sell_qty_acc = 0, 0

        if pos_side == '1':  # Long
            # Take one buy at a time
            if buys[buy_idx]['exec_qty'] > 0:
                buy_trades.append(buys[buy_idx])
                buy_qty_acc = buys[buy_idx]['exec_qty']
            # Match with sells
            while sell_idx < len(sells) and sell_qty_acc < buy_qty_acc:
                if sells[sell_idx]['exec_qty'] > 0:
                    sell_trades.append(sells[sell_idx])
                    sell_qty_acc += sells[sell_idx]['exec_qty']
                sell_idx += 1
            matched_qty = min(buy_qty_acc, sell_qty_acc)
            buy_avg = sum(t['price'] * t['exec_qty'] for t in buy_trades) / buy_qty_acc
            sell_avg = sum(t['price'] * t['exec_qty'] for t in sell_trades) / sell_qty_acc
            total_fee = sum(t['fee'] for t in buy_trades) + sum(t['fee'] for t in sell_trades)
            pnl = (sell_avg - buy_avg) * matched_qty - total_fee
            closed_positions.append({
                'symbol': symbol,
                'pos_side': pos_side,
                'open_time': min(t['timestamp'] for t in buy_trades),
                'close_time': max(t['timestamp'] for t in sell_trades),
                'realized_pnl': pnl
            })
            # Reduce quantities
            buys[buy_idx]['exec_qty'] -= matched_qty
            for t in sell_trades:
                t['exec_qty'] -= matched_qty * (t['exec_qty'] / sell_qty_acc)
            if buys[buy_idx]['exec_qty'] <= 1e-10:  # Small epsilon for float precision
                buy_idx += 1

        else:  # Short
            # Take one sell at a time
            if sells[sell_idx]['exec_qty'] > 0:
                sell_trades.append(sells[sell_idx])
                sell_qty_acc = sells[sell_idx]['exec_qty']
            # Match with buys
            while buy_idx < len(buys) and buy_qty_acc < sell_qty_acc:
                if buys[buy_idx]['exec_qty'] > 0:
                    buy_trades.append(buys[buy_idx])
                    buy_qty_acc += buys[buy_idx]['exec_qty']
                buy_idx += 1
            matched_qty = min(sell_qty_acc, buy_qty_acc)
            sell_avg = sum(t['price'] * t['exec_qty'] for t in sell_trades) / sell_qty_acc
            buy_avg = sum(t['price'] * t['exec_qty'] for t in buy_trades) / buy_qty_acc
            total_fee = sum(t['fee'] for t in sell_trades) + sum(t['fee'] for t in buy_trades)
            pnl = (sell_avg - buy_avg) * matched_qty - total_fee
            closed_positions.append({
                'symbol': symbol,
                'pos_side': pos_side,
                'open_time': min(t['timestamp'] for t in sell_trades),
                'close_time': max(t['timestamp'] for t in buy_trades),
                'realized_pnl': pnl
            })
            # Reduce quantities
            sells[sell_idx]['exec_qty'] -= matched_qty
            for t in buy_trades:
                t['exec_qty'] -= matched_qty * (t['exec_qty'] / buy_qty_acc)
            if sells[sell_idx]['exec_qty'] <= 1e-10:
                sell_idx += 1

print("Closed positions:", len(closed_positions))
if closed_positions:
    print("First few closed positions:", closed_positions[:5])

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
    total_buy_qty = sum(max(b['exec_qty'], 0) for b in data['buys'])  # Use max to avoid negative residuals
    total_sell_qty = sum(max(s['exec_qty'], 0) for s in data['sells'])
    if pos_side == '1' and total_buy_qty > total_sell_qty:
        remaining = total_buy_qty - total_sell_qty
        print(f"Open Long {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(b['timestamp'] for b in data['buys']) / 1000).isoformat()}")
    elif pos_side == '2' and total_sell_qty > total_buy_qty:
        remaining = total_sell_qty - total_buy_qty
        print(f"Open Short {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(s['timestamp'] for s in data['sells']) / 1000).isoformat()}")