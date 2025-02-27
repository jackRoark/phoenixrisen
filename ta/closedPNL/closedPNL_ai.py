from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime, timedelta

thisSubAcct = 'five'                                                #|||||
# ********************************************************
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
# ********************************************************   

# Get timestamps for yesterday
now = datetime.utcnow()
yesterday_start = int((now - timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0).timestamp() * 1000)
yesterday_end = int((now - timedelta(days=1)).replace(hour=23, minute=59, second=59, microsecond=999999).timestamp() * 1000)

# Fetch all trades from yesterday
trades = exchange.fetch_my_trades(symbol=None, since=yesterday_start, limit=1000)
print("Trades response:", trades[:5])  # Debug: first 5 entries

# Organize trades by symbol and side
positions = {}
for trade in trades:
    if not (yesterday_start <= trade['timestamp'] <= yesterday_end):
        continue

    symbol = trade['symbol']
    side = trade['side']  # 'buy' or 'sell'
    qty = float(trade['info']['execQtyRq'])
    price = float(trade['info']['execPriceRp'])
    fee = float(trade['info']['execFeeRv'])
    timestamp = trade['timestamp']

    if symbol not in positions:
        positions[symbol] = {'buys': [], 'sells': [], 'closed_pnl': 0}

    if side == 'buy':
        positions[symbol]['buys'].append({'qty': qty, 'price': price, 'fee': fee, 'timestamp': timestamp})
    elif side == 'sell':
        positions[symbol]['sells'].append({'qty': qty, 'price': price, 'fee': fee, 'timestamp': timestamp})

# Calculate PNL for closed positions
closed_positions = {}
for symbol, data in positions.items():
    buys = sorted(data['buys'], key=lambda x: x['timestamp'])  # FIFO order
    sells = sorted(data['sells'], key=lambda x: x['timestamp'])

    if not sells:  # Skip if no sells to match
        print(f"{symbol}: No sell trades found to calculate PNL. Open buys: {sum(b['qty'] for b in buys)} units.")
        continue

    remaining_buy_qty = sum(b['qty'] for b in buys)
    buy_trades = buys[:]

    for sell in sells:
        sell_qty = sell['qty']
        sell_price = sell['price']
        sell_fee = sell['fee']
        sell_time = sell['timestamp']

        while sell_qty > 0 and remaining_buy_qty > 0 and buy_trades:
            buy = buy_trades[0]
            matched_qty = min(sell_qty, buy['qty'])

            # Calculate PNL: (Sell Price - Buy Price) × Matched Qty - Fees
            pnl = (sell_price - buy['price']) * matched_qty - (buy['fee'] + sell_fee if matched_qty == sell_qty else buy['fee'] * (matched_qty / buy['qty']))

            if symbol not in closed_positions:
                closed_positions[symbol] = {
                    'open_time': buy['timestamp'],
                    'close_time': sell_time,
                    'realized_pnl': 0
                }
            closed_positions[symbol]['realized_pnl'] += pnl

            sell_qty -= matched_qty
            buy['qty'] -= matched_qty
            remaining_buy_qty -= matched_qty

            if buy['qty'] <= 0:
                buy_trades.pop(0)
            else:
                buy['fee'] *= (buy['qty'] / (buy['qty'] + matched_qty))

# Convert timestamps to readable format
for symbol, data in closed_positions.items():
    data['open_time'] = datetime.utcfromtimestamp(data['open_time'] / 1000).isoformat()
    data['close_time'] = datetime.utcfromtimestamp(data['close_time'] / 1000).isoformat()

# Print results
counter = 1
for symbol, data in closed_positions.items():
    print(f"{counter}: {symbol}, Open: {data['open_time']}, Close: {data['close_time']}, Realized PNL: {data['realized_pnl']:.4f} USDT")
    counter += 1

if not closed_positions:
    print("No closed positions with matching buy/sell trades found for yesterday.")