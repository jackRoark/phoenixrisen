# 4. Example Usage with Multiple Coins or Positions

# 1. For a Single Coin
realised_pnl = calculate_pnl(json_fetchMyTrades, coin='JUPUSDT')
print(f"Realised PNL for JUPUSDT: {realised_pnl} USDT")

# 2. For a Specific Position
realised_pnl = calculate_pnl(json_fetchMyTrades, position_id='position_123')
print(f"Realised PNL for position_123: {realised_pnl} USDT")