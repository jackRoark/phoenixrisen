
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3')) # fn_getExchangeForThisSubAcct in fns_ccxt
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

# Fetch yesterday's trades
trades = exchange.fetch_my_trades(symbol=None, since=yesterday_start)

# Filter trades that were fully closed
closed_positions = {}

for trade in trades:
    symbol = trade['symbol']
    timestamp = trade['timestamp']
    realized_pnl = trade.get('info', {}).get('closedPnl', 0)  # Phemex-specific

    # Store first and last trade times for position open/close
    if symbol not in closed_positions:
        closed_positions[symbol] = {'open_time': timestamp, 'close_time': timestamp, 'realized_pnl': 0}
    else:
        closed_positions[symbol]['close_time'] = timestamp

    # Sum realized PNL
    closed_positions[symbol]['realized_pnl'] += float(realized_pnl)

# Convert timestamps to readable format
for symbol, data in closed_positions.items():
    data['open_time'] = datetime.utcfromtimestamp(data['open_time'] / 1000).isoformat()
    data['close_time'] = datetime.utcfromtimestamp(data['close_time'] / 1000).isoformat()

counter= 1
for symbol, data in closed_positions.items():
    print(f"{counter}: {symbol}, Open::{data['open_time']}, Close::{data['close_time']}, Realized PNL: {data['realized_pnl']}")
    counter += 1   
