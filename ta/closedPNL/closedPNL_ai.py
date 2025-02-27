from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime, timedelta
import ccxt

thisSubAcct = 'five'                                                #|||||
# ********************************************************
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
# ********************************************************   

# Get timestamps for yesterday
now = datetime.utcnow()
yesterday_start = int((now - timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0).timestamp() * 1000)
yesterday_end = int((now - timedelta(days=1)).replace(hour=23, minute=59, second=59, microsecond=999999).timestamp() * 1000)

# Try fetching positions with error handling
closed_positions = {}
try:
    positions = exchange.fetch_positions(symbols=None, params={'currency': 'USD'})  # Explicitly specify currency
    print("Positions response:", positions)  # Debug output

    for position in positions:
        symbol = position['symbol']
        close_timestamp = position.get('timestamp')  # Adjust to 'closeTime' if available
        realized_pnl = float(position.get('info', {}).get('curTermRealisedPnlRv', 0))

        if realized_pnl == 0 or not close_timestamp:
            continue

        if close_timestamp < 1e12:  # Convert seconds to milliseconds if needed
            close_timestamp *= 1000

        if yesterday_start <= close_timestamp <= yesterday_end:
            if symbol not in closed_positions:
                closed_positions[symbol] = {
                    'open_time': position.get('timestamp'),  # Adjust to 'openTime' if available
                    'close_time': close_timestamp,
                    'realized_pnl': realized_pnl
                }
            else:
                closed_positions[symbol]['realized_pnl'] += realized_pnl
                closed_positions[symbol]['close_time'] = max(closed_positions[symbol]['close_time'], close_timestamp)

except ccxt.ExchangeError as e:
    print(f"Failed to fetch positions: {e}")
    # Fallback to fetch_ledger as an alternative
    print("Trying fetch_ledger instead...")
    try:
        ledger = exchange.fetch_ledger(currency='USD', since=yesterday_start, limit=1000)
        print("Ledger response:", ledger)  # Debug output
        for entry in ledger:
            if 'realizedPnl' in entry['info'] or 'curTermRealisedPnlRv' in entry['info']:
                symbol = entry.get('symbol', 'Unknown')
                timestamp = entry['timestamp']
                realized_pnl = float(entry['info'].get('curTermRealisedPnlRv', entry['info'].get('realizedPnl', 0)))

                if realized_pnl == 0 or not timestamp:
                    continue

                if yesterday_start <= timestamp <= yesterday_end:
                    if symbol not in closed_positions:
                        closed_positions[symbol] = {
                            'open_time': timestamp,  # Ledger might not have open time
                            'close_time': timestamp,
                            'realized_pnl': realized_pnl
                        }
                    else:
                        closed_positions[symbol]['realized_pnl'] += realized_pnl
    except ccxt.ExchangeError as e:
        print(f"Failed to fetch ledger: {e}")

# Convert timestamps to readable format
for symbol, data in closed_positions.items():
    data['open_time'] = datetime.utcfromtimestamp(data['open_time'] / 1000).isoformat() if data['open_time'] else "Unknown"
    data['close_time'] = datetime.utcfromtimestamp(data['close_time'] / 1000).isoformat()

# Print results
counter = 1
for symbol, data in closed_positions.items():
    print(f"{counter}: {symbol}, Open::{data['open_time']}, Close::{data['close_time']}, Realized PNL: {data['realized_pnl']}")
    counter += 1