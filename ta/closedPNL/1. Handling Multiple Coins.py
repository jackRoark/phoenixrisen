# If the JSON contains trades for multiple coins, you can group the trades by coin before calculating PNL.

from collections import defaultdict

# Group trades by coin
trades_by_coin = defaultdict(list)
for trade in json_fetchMyTrades:
    symbol = trade['info']['symbol']  # e.g., 'JUPUSDT'
    trades_by_coin[symbol].append(trade['info'])

# Calculate PNL for each coin
for symbol, trades in trades_by_coin.items():
    if is_position_closed(trades):  # Check if the position is fully closed
        realised_pnl = calculate_pnl(trades)
        print(f"Realised PNL for {symbol}: {realised_pnl} USDT")