from pathlib import Path
import sys
import pandas as pd
from datetime import datetime

# Add the project directory to the Python path
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *

# Set up exchange
thisSubAcct = 'five'
coin = 'jUp'
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

# Define time range
start_date = datetime(2025, 2, 25, 0, 0, 0, 0)
end_date = datetime(2025, 2, 28, 23, 59, 59)
start_timestamp = int(start_date.timestamp() * 1000)
end_timestamp = int(end_date.timestamp() * 1000)

# Fetch trades
params_fetchMyTrades = {
    'currency': 'USDT',  # Filter by currency
    'ordType': '',  # Optional: Filter by order type
    'start': start_timestamp,  # Start timestamp
    'end': end_timestamp,  # End timestamp
    'offset': 0,  # Pagination offset
    'limit': 200,  # Maximum number of trades to fetch
    'withCount': ''  # Optional: Include total count
}
all_trades = exchange.fetch_my_trades(params=params_fetchMyTrades)

# Filter ZEC trades
zec_trades = [trade for trade in all_trades if trade.get('symbol') == 'ZEC/USDT:USDT']

# Extract requested fields
data = []
headers = ["Action", "execQtyRq", "OrderQtyRq", "execPriceRp ", "PriceRp", "ExecValueRv", "ExecFeeRv", "ExecId", "Timestamp"]
for trade in zec_trades:
    info = trade.get('info', {})  # Use the 'info' field from the trade
    data.append([
        info.get('action', 'N/A'),  # Action
        info.get('orderQtyRq', 'N/A'),  # OrderQtyRq
        info.get('execQtyRq', 'N/A'),  # execQtyRq
        info.get('execPriceRp', 'N/A'),  # execPriceRp 
        info.get('priceRp', 'N/A'),  # PriceRp
        info.get('execValueRv', 'N/A'),  # ExecValueRv
        info.get('execFeeRv', 'N/A'),  # ExecFeeRv
        info.get('execId', 'N/A'),  # ExecId
        trade.get('timestamp', 'N/A')  # Timestamp in raw format (e.g., 1740604835108)
    ])

# Create a DataFrame with index starting at 1
df = pd.DataFrame(data, columns=headers, index=range(1, len(data) + 1))

# Display the DataFrame
print("\nZEC Trades Table:")
print(df)

# Write the DataFrame to a CSV file
output_csv_path = "zec_trades.csv"
df.to_csv(output_csv_path, index=False)
print(f"\nDataFrame written to {output_csv_path}")