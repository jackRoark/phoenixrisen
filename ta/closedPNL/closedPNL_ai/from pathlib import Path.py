from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime, timedelta

# Set up exchange
thisSubAcct = 'five'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

# Define time range
start_date = datetime(2025, 2, 25, 0, 0, 0, 0)
end_date = datetime(2025, 2, 28, 23, 59, 59)
start_timestamp = int(start_date.timestamp() * 1000)
end_timestamp = int(end_date.timestamp() * 1000)

# Fetch trades (for fees and fallback)
trades = exchange.fetch_my_trades(symbol=None, since=start_timestamp, limit=1000)
print("Total trades fetched:", len(trades))

# Fetch closed orders
params_fetchedClosedOrders = {
    'currency': 'USDT',
    'ordStatus': '',
    'ordType': '',
    'start': start_timestamp,
    'offset': 0,
    'limit': 200
}
closed_orders = exchange.fetchClosedOrders(params=params_fetchedClosedOrders)
print("Total closed orders fetched:", len(closed_orders))