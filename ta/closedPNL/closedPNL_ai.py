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

# Organize trades into individual positions
positions = []
for trade in trades:
    if not (yesterday_start <= trade['timestamp'] <= yesterday_end):
        continue
    symbol = trade['symbol']
    side = trade['side']
    pos_side = trade['info'].get('posSide', '1')
    qty = float(trade['info']['execQtyRq'])
    price = float(trade['info']['execPriceRp'])
    fee = float(trade['info']['execFeeRv'])
    timestamp = trade['timestamp']
    exec_id = trade['info']['execId']  # Unique identifier for each trade

    positions.append({
        'symbol': symbol,
        'pos_side': pos_side,
        'side': side,
        'qty': qty,
        'price': price,
        'fee': fee,
        'timestamp': timestamp,
        'exec_id': exec_id
    })

# Sort trades by timestamp to process in order
positions.sort(key=lambda x: x['timestamp'])

# Match trades into closed positions
closed_positions = []
open_trades = {'1': {}, '2': {}}  # '1' for longs (buy opens), '2' for shorts (sell opens)

for trade in positions:
    symbol = trade['symbol']
    pos_side = trade['pos_side']
    side = trade['side']

    if pos_side == '1':  # Long
        if side == 'buy':
            open_trades[pos_side][trade['exec_id']] = trade
        elif side == 'sell' and open_trades[pos_side]:
            # Find the earliest buy to close
            buy_id = min(open_trades[pos_side].keys(), key=lambda k: open_trades[pos_side][k]['timestamp'])
            buy = open_trades[pos_side].pop(buy_id)
            matched_qty = min(buy['qty'], trade['qty'])
            base_pnl = (trade['price'] - buy['price']) * matched_qty
            realized_pnl = base_pnl - (buy['fee'] + trade['fee'])
            closed_positions.append({
                'symbol': symbol,
                'pos_side': pos_side,
                'open_time': buy['timestamp'],
                'close_time': trade['timestamp'],
                'realized_pnl': realized_pnl
            })
            # Handle remaining qty if any
            if trade['qty'] > matched_qty:
                trade['qty'] -= matched_qty
                positions.append(trade)  # Reprocess remaining sell
            if buy['qty'] > matched_qty:
                buy['qty'] -= matched_qty
                open_trades[pos_side][buy['exec_id']] = buy

    elif pos_side == '2':  # Short
        if side == 'sell':
            open_trades[pos_side][trade['exec_id']] = trade
        elif side == 'buy' and open_trades[pos_side]:
            # Find the earliest sell to close
            sell_id = min(open_trades[pos_side].keys(), key=lambda k: open_trades[pos_side][k]['timestamp'])
            sell = open_trades[pos_side].pop(sell_id)
            matched_qty = min(sell['qty'], trade['qty'])
            base_pnl = (sell['price'] - trade['price']) * matched_qty
            realized_pnl = base_pnl - (sell['fee'] + trade['fee'])
            closed_positions.append({
                'symbol': symbol,
                'pos_side': pos_side,
                'open_time': sell['timestamp'],
                'close_time': trade['timestamp'],
                'realized_pnl': realized_pnl
            })
            # Handle remaining qty if any
            if trade['qty'] > matched_qty:
                trade['qty'] -= matched_qty
                positions.append(trade)  # Reprocess remaining buy
            if sell['qty'] > matched_qty:
                sell['qty'] -= matched_qty
                open_trades[pos_side][sell['exec_id']] = sell

# Convert timestamps to readable format
for pos in closed_positions:
    pos['open_time'] = datetime.utcfromtimestamp(pos['open_time'] / 1000).isoformat()
    pos['close_time'] = datetime.utcfromtimestamp(pos['close_time'] / 1000).isoformat()

# Print results
counter = 1
for pos in closed_positions:
    pos_type = 'Long' if pos['pos_side'] == '1' else 'Short'
    print(f"{counter}: {pos['symbol']} ({pos_type}), Open: {pos['open_time']}, Close: {pos['close_time']}, Realized PNL: {pos['realized_pnl']:.4f} USDT")
    counter += 1

if not closed_positions:
    print("No closed positions found for yesterday.")
else:
    for pos_side, trades in open_trades.items():
        for trade in trades.values():
            pos_type = 'Long' if pos_side == '1' else 'Short'
            print(f"Open {pos_type} {trade['symbol']}: {trade['qty']} units @ {trade['price']}, Timestamp: {datetime.utcfromtimestamp(trade['timestamp'] / 1000).isoformat()}")