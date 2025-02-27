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

# Group trades by symbol, pos_side, and order_qty
positions = {}
for trade in all_trades:
    key = (trade['symbol'], trade['pos_side'], trade['order_qty'])
    if key not in positions:
        positions[key] = {'buys': [], 'sells': []}
    if trade['side'] == 'buy':
        positions[key]['buys'].append(trade)
    else:
        positions[key]['sells'].append(trade)

# Match positions and calculate PNL
closed_positions = []
for key, data in positions.items():
    symbol, pos_side, order_qty = key
    buys = sorted(data['buys'], key=lambda x: x['timestamp'])
    sells = sorted(data['sells'], key=lambda x: x['timestamp'])

    if pos_side == '1' and buys and sells:  # Long
        total_buy_qty = sum(b['exec_qty'] for b in buys)
        total_sell_qty = sum(s['exec_qty'] for s in sells)
        matched_qty = min(total_buy_qty, total_sell_qty)
        if matched_qty == order_qty:
            buy_cost = sum(b['price'] * b['exec_qty'] for b in buys) / total_buy_qty
            sell_price = sum(s['price'] * s['exec_qty'] for s in sells) / total_sell_qty
            total_fee = sum(b['fee'] for b in buys) + sum(s['fee'] for s in sells)
            pnl = (sell_price - buy_cost) * matched_qty - total_fee
            closed_positions.append({
                'symbol': symbol,
                'pos_side': pos_side,
                'open_time': min(b['timestamp'] for b in buys),
                'close_time': max(s['timestamp'] for s in sells),
                'realized_pnl': pnl
            })

    elif pos_side == '2' and sells and buys:  # Short
        total_sell_qty = sum(s['exec_qty'] for s in sells)
        total_buy_qty = sum(b['exec_qty'] for b in buys)
        matched_qty = min(total_sell_qty, total_buy_qty)
        if matched_qty == order_qty:
            sell_price = sum(s['price'] * s['exec_qty'] for s in sells) / total_sell_qty
            buy_cost = sum(b['price'] * b['exec_qty'] for b in buys) / total_buy_qty
            total_fee = sum(s['fee'] for s in sells) + sum(b['fee'] for b in buys)
            pnl = (sell_price - buy_cost) * matched_qty - total_fee
            closed_positions.append({
                'symbol': symbol,
                'pos_side': pos_side,
                'open_time': min(s['timestamp'] for s in sells),
                'close_time': max(b['timestamp'] for b in buys),
                'realized_pnl': pnl
            })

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

# Report open positions
for key, data in positions.items():
    symbol, pos_side, order_qty = key
    buys = data['buys']
    sells = data['sells']
    total_buy_qty = sum(b['exec_qty'] for b in buys)
    total_sell_qty = sum(s['exec_qty'] for s in sells)
    if pos_side == '1' and total_buy_qty > total_sell_qty:
        remaining = total_buy_qty - total_sell_qty
        print(f"Open Long {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(b['timestamp'] for b in buys) / 1000).isoformat()}")
    elif pos_side == '2' and total_sell_qty > total_buy_qty:
        remaining = total_sell_qty - total_buy_qty
        print(f"Open Short {symbol}: {remaining:.8f} units, Timestamp: {datetime.utcfromtimestamp(min(s['timestamp'] for s in sells) / 1000).isoformat()}")