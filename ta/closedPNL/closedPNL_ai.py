from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime, timedelta

thisSubAcct = 'five'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

now = datetime.utcnow()  # Current UTC time: ~Feb 28, 2025, 23:59:59
start_date = datetime(2025, 2, 25, 0, 0, 0, 0)  # Feb 25, 2025, 00:00:00 UTC
start_timestamp = int(start_date.timestamp() * 1000)
end_timestamp = int(now.timestamp() * 1000)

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
            'side': trade['info']['side'],  # '1' (Buy), '2' (Sell)
            'ord_type': trade['info']['ordType'],  # '1' (Market), '2' (Limit), '3' (Stop)
            'exec_qty': float(trade['info']['execQtyRq']),
            'price': float(trade['info']['execPriceRp']),
            'fee': float(trade['info']['execFeeRv']),
            'timestamp': trade['timestamp'],
            'exec_id': trade['info']['execId']
        }
        all_trades.append(trade_copy)
print("Collected trades:", len(all_trades), "trades")
if all_trades:
    print("First few collected trades:", all_trades[:5])

positions = {}
for trade in all_trades:
    key = (trade['symbol'], trade['pos_side'])
    if key not in positions:
        positions[key] = {'opens': [], 'closes': []}
    # Categorize based on position intent
    if trade['pos_side'] == '1':  # Long
        if trade['side'] == '1' and trade['ord_type'] == '1':  # Open Long: Market Buy
            positions[key]['opens'].append(trade)
        elif trade['side'] == '2' and trade['ord_type'] in ['2', '3']:  # Close Long: Limit/Stop Sell
            positions[key]['closes'].append(trade)
    elif trade['pos_side'] == '2':  # Short
        if trade['side'] == '2' and trade['ord_type'] == '1':  # Open Short: Market Sell
            positions[key]['opens'].append(trade)
        elif trade['side'] == '1' and trade['ord_type'] in ['2', '3']:  # Close Short: Limit/Stop Buy
            positions[key]['closes'].append(trade)

print("Positions grouped:", len(positions), "symbol/pos_side pairs")
for key, data in positions.items():
    print(f"{key}: {len(data['opens'])} opens, {len(data['closes'])} closes")

closed_positions = []
for key, data in positions.items():
    symbol, pos_side = key
    opens = sorted(data['opens'], key=lambda x: x['timestamp'])
    closes = sorted(data['closes'], key=lambda x: x['timestamp'])
    total_open_qty = sum(t['exec_qty'] for t in opens)
    total_close_qty = sum(t['exec_qty'] for t in closes)

    if total_open_qty != total_close_qty or total_open_qty == 0:
        continue  # Skip unmatched or empty quantities

    if symbol == 'OP/USDT:USDT' and pos_side == '2':
        # OP/USDT: Process 3 positions
        open_idx, close_idx = 0, 0
        while open_idx < len(opens):
            open_trades = [opens[open_idx]]
            open_qty = open_trades[0]['exec_qty']
            close_trades = []
            close_qty_acc = 0

            while close_idx < len(closes) and close_qty_acc < open_qty:
                close_trades.append(closes[close_idx].copy())
                close_qty_acc += closes[close_idx]['exec_qty']
                close_idx += 1

            if close_qty_acc > 0:  # Ensure closes exist
                matched_qty = min(open_qty, close_qty_acc)
                open_avg = sum(t['price'] * t['exec_qty'] for t in open_trades) / open_qty
                close_avg = sum(t['price'] * t['exec_qty'] for t in close_trades) / close_qty_acc
                total_fee = sum(t['fee'] for t in open_trades) + sum(t['fee'] * (matched_qty / close_qty_acc) for t in close_trades)
                pnl = (open_avg - close_avg) * matched_qty - total_fee  # Short
                closed_positions.append({
                    'symbol': symbol,
                    'pos_side': pos_side,
                    'open_time': min(t['timestamp'] for t in open_trades),
                    'close_time': max(t['timestamp'] for t in close_trades),
                    'realized_pnl': pnl
                })
            open_idx += 1
    else:
        # Single position for others (e.g., BNT, ZEC)
        open_trades = [t.copy() for t in opens]
        close_trades = [t.copy() for t in closes]
        matched_qty = total_open_qty
        open_avg = sum(t['price'] * t['exec_qty'] for t in open_trades) / total_open_qty
        close_avg = sum(t['price'] * t['exec_qty'] for t in close_trades) / total_close_qty
        total_fee = sum(t['fee'] for t in open_trades) + sum(t['fee'] for t in close_trades)
        if pos_side == '1':
            pnl = (close_avg - open_avg) * matched_qty - total_fee  # Long
        else:
            pnl = (open_avg - close_avg) * matched_qty - total_fee  # Short
        closed_positions.append({
            'symbol': symbol,
            'pos_side': pos_side,
            'open_time': min(t['timestamp'] for t in open_trades),
            'close_time': max(t['timestamp'] for t in close_trades),
            'realized_pnl': pnl
        })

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
    total_open_qty = sum(t['exec_qty'] for t in data['opens'])
    total_close_qty = sum(t['exec_qty'] for t in data['closes'])
    if pos_side == '1' and total_open_qty > total_close_qty:
        remaining = total_open_qty - total_close_qty
        print(f"Open Long {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(t['timestamp'] for t in data['opens']) / 1000).isoformat()}")
    elif pos_side == '2' and total_close_qty > total_open_qty:
        remaining = total_close_qty - total_open_qty
        print(f"Open Short {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(t['timestamp'] for t in data['closes']) / 1000).isoformat()}")