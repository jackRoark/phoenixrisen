# 2. Handling Multiple Positions
# If the JSON contains trades for multiple positions (e.g., multiple short/long positions opened and closed at different times), you can group trades by position. 

# Group trades by position (assuming each position has a unique identifier)
trades_by_position = defaultdict(list)
for trade in json_fetchMyTrades:
    position_id = get_position_id(trade)  # Define a function to identify positions
    trades_by_position[position_id].append(trade['info'])

# Calculate PNL for each position
for position_id, trades in trades_by_position.items():
    if is_position_closed(trades):  # Check if the position is fully closed
        realised_pnl = calculate_pnl(trades)
        print(f"Realised PNL for position {position_id}: {realised_pnl} USDT")