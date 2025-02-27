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
# print("Trades response:", trades[:5])

positions = {}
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

    key = (symbol, pos_side)
    if key not in positions:
        positions[key] = {'buys': [], 'sells': [], 'total_fee': 0}
    positions[key]['total_fee'] += fee
    if side == 'buy':
        positions[key]['buys'].append({'qty': qty, 'price': price, 'timestamp': timestamp})
    elif side == 'sell':
        positions[key]['sells'].append({'qty': qty, 'price': price, 'timestamp': timestamp})

closed_positions = {}
for (symbol, pos_side), data in positions.items():
    buys = sorted(data['buys'], key=lambda x: x['timestamp'])
    sells = sorted(data['sells'], key=lambda x: x['timestamp'])
    total_fee = data['total_fee']

    if pos_side == '1':  # Long
        if not sells:
            print(f"{symbol} (Long): No sells. Open buys: {sum(b['qty'] for b in buys)}")
            continue
        opening, closing = buys, sells
    elif pos_side == '2':  # Short
        if not buys:
            print(f"{symbol} (Short): No buys. Open sells: {sum(s['qty'] for s in sells)}")
            continue
        opening, closing = sells, buys
    else:
        continue

    base_pnl = 0
    open_trades = opening[:]
    for close in closing:
        close_qty = close['qty']
        close_price = close['price']
        close_time = close['timestamp']

        while close_qty > 0 and open_trades:
            open = open_trades[0]
            matched_qty = min(close_qty, open['qty'])
            sell_price = close_price if pos_side == '1' else open['price']
            buy_price = open['price'] if pos_side == '1' else close_price
            base_pnl += (sell_price - buy_price) * matched_qty

            if not closed_positions.get(symbol):
                closed_positions[symbol] = {
                    'open_time': open['timestamp'],
                    'close_time': close_time,
                    'realized_pnl': 0,
                    'pos_side': pos_side
                }

            close_qty -= matched_qty
            open['qty'] -= matched_qty
            if open['qty'] <= 0:
                open_trades.pop(0)

    if symbol in closed_positions:
        closed_positions[symbol]['realized_pnl'] = base_pnl - total_fee

for symbol, data in closed_positions.items():
    data['open_time'] = datetime.utcfromtimestamp(data['open_time'] / 1000).isoformat()
    data['close_time'] = datetime.utcfromtimestamp(data['close_time'] / 1000).isoformat()

counter = 1
import pandas as pd
data_list = []
for symbol, data in closed_positions.items():
    pos_type = 'Long' if data['pos_side'] == '1' else 'Short'
    print(f"{counter}: {symbol} ({pos_type}), Open: {data['open_time']}, Close: {data['close_time']}, Realized PNL: {data['realized_pnl']:.4f} USDT")
    counter += 1
    data_list.append({
        'Counter': counter,
        'Symbol': symbol,
        'Position Type': pos_type,
        'Open Time': data['open_time'],
        'Close Time': data['close_time'],
        'Realized PNL (USDT)': round(data['realized_pnl'], 4)
    })
    
df = pd.DataFrame(data_list)
df['Running Total PNL (USDT)'] = df['Realized PNL (USDT)'].cumsum()

print(df)

if not closed_positions:
    print("No closed positions found for yesterday.")
    
