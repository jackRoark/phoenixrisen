from tabulate import tabulate

# Example trades_thiscoin data (for demonstration)
trades_thiscoin = [
    {"symbol": "BTCUSD", "orderQtyRq": 1.5, "execQtyRq": 1.2, "side": "Buy", "posSide": "1"},
    {"symbol": "ETHUSD", "orderQtyRq": 2.0, "execQtyRq": 1.8, "side": "Sell", "posSide": "2"},
    {"symbol": "LTCUSD", "orderQtyRq": 0.5, "execQtyRq": 0.5, "side": "Buy", "posSide": "3"},
    {"symbol": "XRPUSD", "orderQtyRq": 1.0, "execQtyRq": 0.8, "side": "Sell", "posSide": "4"},  # Invalid posSide
]

# Lambda function to map posSide numbers to strings
shortLong = lambda posSide: (
    'Long'   if posSide == '1' else   # 'Long (merged)'
    'Short'  if posSide == '2' else   # 'Short (merged)'
    'Merged' if posSide == '3' else   # 'Merged'
    'error_posSide'                   # Default for invalid posSide
)

# Initialize an empty list to store trade data
trade_data = []

# Loop through each trade and extract relevant fields
for trade in trades_thiscoin:
    symbol = trade['symbol']
    size_ordered = trade['orderQtyRq']
    size_filled = trade['execQtyRq']
    buySell = trade['side']
    posSide = trade['posSide']
    
    # Apply the lambda function to posSide to get shortLong value
    shortLong_value = shortLong(posSide)
    
    # Append the extracted data as a list to trade_data
    trade_data.append([symbol, size_ordered, size_filled, buySell, shortLong_value])

# Define headers for the table
headers = ["Symbol", "Size Ordered", "Size Filled", "Buy/Sell", "Short/Long"]

# Create and print the table using tabulate
table = tabulate(trade_data, headers, tablefmt="grid")
print(table)