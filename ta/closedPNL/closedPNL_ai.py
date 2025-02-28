from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime, timedelta

# Initialize exchange
thisSubAcct = 'five'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

# Define timeframe
now = datetime.utcnow()
start_date = datetime(2025, 2, 25, 0, 0, 0, 0)
start_timestamp = int(start_date.timestamp() * 1000)
end_timestamp = int(now.timestamp() * 1000)

# Fetch trades (for reference)
trades = exchange.fetch_my_trades(symbol=None, since=start_timestamp, limit=1000)
print("Total trades fetched:", len(trades))
print("Trades response (first 5):", trades[:5])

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
print("Closed orders response (first 5):", closed_orders[:5])

# Symbols to process
symbols = ['OP/USDT:USDT', 'ZEC/USDT:USDT']

# Filter orders for OP and ZEC
filtered_orders = [o for o in closed_orders if o['symbol'] in symbols and o['status'] == 'closed']

# Categorize orders by symbol and position side
order_positions = {}
for order in filtered_orders:
    symbol = order['symbol'].split('/')[0]  # e.g., 'OP' or 'ZEC'
    pos_side = order['info'].get('posSide', '1')
    key = (symbol, pos_side)
    if key not in order_positions:
        order_positions[key] = {'opens': [], 'closes': []}
    if pos_side == '2':  # Short positions only
        if order['side'] == 'sell' and order['info'].get('ordType') == '1':  # Market Sell (Open Short)
            order_positions[key]['opens'].append(order)
        elif order['side'] == 'buy' and order['info'].get('ordType') in ['2', '3']:  # Limit/Stop Buy (Close Short)
            order_positions[key]['closes'].append(order)

# Calculate positions and PNL
results = []
for key in order_positions:
    symbol, pos_side = key
    if pos_side != '2':  # Skip non-Short positions
        continue
    opens = sorted(order_positions[key]['opens'], key=lambda x: x['timestamp'])
    closes = sorted(order_positions[key]['closes'], key=lambda x: x['timestamp'])
    
    if not opens or not closes:
        print(f"No complete Short position found for {symbol}")
        continue

    open_idx, close_idx = 0, 0
    while open_idx < len(opens) and close_idx < len(closes):
        open_order = opens[open_idx]
        close_order = closes[close_idx]
        
        if open_order['filled'] == close_order['filled']:
            open_avg = open_order['average']
            close_avg = close_order['average']
            quantity = open_order['filled']
            # Gross PNL for Short: (Sell - Buy) * Quantity
            gross_pnl = (open_avg - close_avg) * quantity
            # Approximate fees using trade data fee rate (0.0006) and order cost
            open_fee = float(open_order['cost']) * 0.0006
            close_fee = float(close_order['cost']) * 0.0006
            total_fee = open_fee + close_fee
            net_pnl = gross_pnl - total_fee
            results.append({
                'symbol': symbol,
                'order_size': quantity,
                'pnl': net_pnl
            })
            open_idx += 1
            close_idx += 1
        elif open_order['filled'] > close_order['filled']:
            close_idx += 1  # Partial close, skip for simplicity
        else:
            open_idx += 1

# Output results
print("\nResults:")
if not results:
    print("No Short positions found for OP or ZEC with matching open/close orders.")
else:
    for result in results:
        print(f"{result['symbol']}: Order Size: {result['order_size']}, PNL: {result['pnl']:.4f}")