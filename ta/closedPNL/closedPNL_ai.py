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

# Organize trades by symbol and position side
positions = {}
for trade in trades:
    if not (yesterday_start <= trade['timestamp'] <= yesterday_end):
        continue

    symbol = trade['symbol']
    side = trade['side']  # 'buy' or 'sell'
    pos_side = trade['info'].get('posSide', '1')  # '1' for long, '2' for short
    qty = float(trade['info']['execQtyRq'])
    price = float(trade['info']['execPriceRp'])
    fee = float(trade['info']['execFeeRv'])
    timestamp = trade['timestamp']

    key = (symbol, pos_side)  # Unique key for long/short positions
    if key not in positions:
        positions[key] = {'buys': [], 'sells': [], 'closed_pnl': 0}

    if side == 'buy':
        positions[key]['buys'].append({'qty': qty, 'price': price, 'fee': fee, 'timestamp': timestamp})
    elif side == 'sell':
        positions[key]['sells'].append({'qty': qty, 'price': price, 'fee': fee, 'timestamp': timestamp})

# Calculate PNL for closed positions
closed_positions = {}
for (symbol, pos_side), data in positions.items():
    buys = sorted(data['buys'], key=lambda x: x['timestamp'])
    sells = sorted(data['sells'], key=lambda x: x['timestamp'])

    if pos_side == '1':  # Long: Buy opens, Sell closes
        if not sells:
            print(f"{symbol} (Long): No sell trades to close. Open buys: {sum(b['qty'] for b in buys)} units.")
            continue
        opening_trades, closing_trades = buys, sells
    elif pos_side == '2':  # Short: Sell opens, Buy closes
        if not buys:
            print(f"{symbol} (Short): No buy trades to close. Open sells: {sum(s['qty'] for s in sells)} units.")
            continue
        opening_trades, closing_trades = sells, buys
    else:
        print(f"{symbol}: Unknown posSide {pos_side}, skipping.")
        continue

    open_trades = opening_trades[:]
    for close in closing_trades:
        close_qty = close['qty']
        close_price = close['price']
        close_fee = close['fee']
        close_time = close['timestamp']

        while close_qty > 0 and open_trades:
            open = open_trades[0]
            matched_qty = min(close_qty, open['qty'])

            # PNL: (Sell Price - Buy Price) × Qty - Fees, works for both long and short
            sell_price = close_price if pos_side == '1' else open['price']
            buy_price = open['price'] if pos_side == '1' else close_price
            pnl = (sell_price - buy_price) * matched_qty - (open['fee'] + close_fee)

            key = f"{symbol} ({'Long' if pos_side == '1' else 'Short'})"
            if key not in closed_positions:
                closed_positions[key] = {
                    'open_time': open['timestamp'],  # First opening trade
                    'close_time': close_time,        # Closing trade
                    'realized_pnl': 0
                }
            closed_positions[key]['realized_pnl'] += pnl

            close_qty -= matched_qty
            open['qty'] -= matched_qty
            if open['qty'] <= 0:
                open_trades.pop(0)

# Convert timestamps to readable format
for key, data in closed_positions.items():
    data['open_time'] = datetime.utcfromtimestamp(data['open_time'] / 1000).isoformat()
    data['close_time'] = datetime.utcfromtimestamp(data['close_time'] / 1000).isoformat()

# Print results
counter = 1
for key, data in closed_positions.items():
    print(f"{counter}: {key}, Open: {data['open_time']}, Close: {data['close_time']}, Realized PNL: {data['realized_pnl']:.4f} USDT")
    counter += 1

if not closed_positions:
    print("No closed positions with matching buy/sell trades found for yesterday.")