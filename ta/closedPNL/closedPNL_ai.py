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

# Fetch positions (assuming this returns both open and closed positions)
positions = exchange.fetch_positions(symbols=None)

# Filter for closed positions and extract realized PNL
closed_positions = {}

for position in positions:
    symbol = position['symbol']
    # Check if position has a close timestamp or is marked as closed
    close_timestamp = position.get('timestamp')  # Adjust if there's a specific 'closeTime' field
    realized_pnl = float(position.get('info', {}).get('curTermRealisedPnlRv', 0))  # Default to 0 if not found

    # Skip if no realized PNL or no close timestamp
    if realized_pnl == 0 or not close_timestamp:
        continue

    # Convert timestamp to milliseconds if needed
    if close_timestamp < 1e12:  # Assuming it's in seconds if less than this
        close_timestamp *= 1000

    # Check if the position was closed yesterday
    if yesterday_start <= close_timestamp <= yesterday_end:
        if symbol not in closed_positions:
            closed_positions[symbol] = {
                'open_time': position.get('timestamp'),  # May need to adjust to 'openTime' or similar
                'close_time': close_timestamp,
                'realized_pnl': realized_pnl
            }
        else:
            # If multiple closures for the same symbol, sum the PNL
            closed_positions[symbol]['realized_pnl'] += realized_pnl
            closed_positions[symbol]['close_time'] = max(closed_positions[symbol]['close_time'], close_timestamp)

# Convert timestamps to readable format
for symbol, data in closed_positions.items():
    data['open_time'] = datetime.utcfromtimestamp(data['open_time'] / 1000).isoformat() if data['open_time'] else "Unknown"
    data['close_time'] = datetime.utcfromtimestamp(data['close_time'] / 1000).isoformat()

# Print results
counter = 1
for symbol, data in closed_positions.items():
    print(f"{counter}: {symbol}, Open::{data['open_time']}, Close::{data['close_time']}, Realized PNL: {data['realized_pnl']}")
    counter += 1