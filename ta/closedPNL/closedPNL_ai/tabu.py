import json
import pandas as pd

# Load the trades file
with open("D:\_\gitRepos\phoenixRisen\jsonReturned\\fetchMyTrades_ALL_250302_0731.json", 'r') as trades_file:
    all_trades = json.loads(trades_file.read())

# Filter ZEC trades
zec_trades = [trade for trade in all_trades if trade['symbol'] == "ZEC/USDT:USDT"]

# Extract requested fields
data = []
headers = ["Action", "OrderQtyRq", "PriceRp", "ExecValueRv", "ExecFeeRv", "ExecId"]
for trade in zec_trades:
    info = trade['info']
    data.append([
        info.get('action', 'N/A'),
        info.get('orderQtyRq', 'N/A'),
        info.get('priceRp', 'N/A'),
        info.get('execValueRv', 'N/A'),
        info.get('execFeeRv', 'N/A'),
        info.get('execId', 'N/A')
    ])

# Create a DataFrame with index starting at 1
df = pd.DataFrame(data, columns=headers, index=range(1, len(data) + 1))

# Display the DataFrame
print("\nZEC Trades Table:")
print(df)