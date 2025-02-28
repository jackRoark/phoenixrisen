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

# Fetch trades (for fees)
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

# Define symbols
symbols = ['OP/USDT:USDT', 'ZEC/USDT:USDT']

# Filter orders for OP and ZEC, Short positions
filtered_orders = [o for o in closed_orders if o['symbol'] in symbols and o['status'] == 'closed' and o['info'].get('posSide', '1') == '2']

# Debug: Print filtered orders
print("\nFiltered orders for OP and ZEC (Short):", len(filtered_orders))
for o in filtered_orders:
    print(f"Symbol: {o['symbol']}, Side: {o['side']}, Type: {o['info'].get('ordType')}, Qty: {o['filled']}, Timestamp: {o['timestamp']}")

# Process orders by symbol
results = []
for symbol in symbols:
    symbol_orders = [o for o in filtered_orders if o['symbol'] == symbol]
    sorted_orders = sorted(symbol_orders, key=lambda x: x['timestamp'])
    
    if not sorted_orders:
        print(f"No Short orders found for {symbol}")
        continue

    if symbol == 'ZEC/USDT:USDT':
        # Combine all ZEC opens into one position
        position_opens = [o for o in sorted_orders if o['side'] == 'sell' and o['info'].get('ordType') == '1']
        position_closes = [o for o in sorted_orders if o['side'] == 'buy' and o['info'].get('ordType') in ['2', '3']]
        
        total_open_qty = sum(float(o['filled']) for o in position_opens)  # 5.48
        total_close_qty = sum(float(c['filled']) for c in position_closes)
        
        if total_open_qty == total_close_qty and total_open_qty > 0:
            open_trades = [t for o in position_opens for t in trades if t['symbol'] == symbol and t['side'] == 'sell']
            close_trades = [t for c in position_closes for t in trades if t['symbol'] == symbol and t['side'] == 'buy']
            
            if open_trades and close_trades:
                open_avg = sum(float(t['price']) * float(t['amount']) for t in open_trades) / total_open_qty
                close_avg = sum(float(t['price']) * float(t['amount']) for t in close_trades) / total_close_qty
                total_fee = (sum(float(t['fee']['cost']) for t in open_trades if 'fee' in t and t['fee']) +
                             sum(float(t['fee']['cost']) for t in close_trades if 'fee' in t and t['fee']))
                pnl = (open_avg - close_avg) * total_open_qty - total_fee
                results.append({
                    'symbol': symbol.split('/')[0],
                    'order_size': total_open_qty,
                    'pnl': pnl
                })
            else:
                print(f"No matching trades for ZEC position")
    
    elif symbol == 'OP/USDT:USDT':
        # Process OP as separate positions
        opens = [o for o in sorted_orders if o['side'] == 'sell' and o['info'].get('ordType') == '1']
        closes = [o for o in sorted_orders if o['side'] == 'buy' and o['info'].get('ordType') in ['2', '3']]
        close_idx = 0
        
        for open in opens:
            if close_idx >= len(closes):
                break
            open_qty = float(open['filled'])
            position_closes = []
            close_qty_acc = 0
            
            while close_idx < len(closes) and close_qty_acc < open_qty:
                close = closes[close_idx]
                position_closes.append(close)
                close_qty_acc += float(close['filled'])
                close_idx += 1
            
            if close_qty_acc >= open_qty:
                total_open_qty = open_qty
                total_close_qty = sum(float(c['filled']) for c in position_closes)
                if total_open_qty <= total_close_qty:
                    open_trades = [t for t in trades if t['symbol'] == symbol and t['side'] == 'sell' and abs(t['timestamp'] - open['timestamp']) < 1000]
                    close_trades = [t for c in position_closes for t in trades if t['symbol'] == symbol and t['side'] == 'buy' and abs(t['timestamp'] - c['timestamp']) < 1000]
                    
                    if open_trades and close_trades:
                        open_avg = sum(float(t['price']) * float(t['amount']) for t in open_trades) / total_open_qty
                        close_avg = sum(float(t['price']) * float(t['amount']) for t in close_trades) / total_close_qty
                        total_fee = (sum(float(t['fee']['cost']) for t in open_trades if 'fee' in t and t['fee']) +
                                     sum(float(t['fee']['cost']) for t in close_trades if 'fee' in t and t['fee']))
                        pnl = (open_avg - close_avg) * total_open_qty - total_fee
                        results.append({
                            'symbol': symbol.split('/')[0],
                            'order_size': total_open_qty,
                            'pnl': pnl
                        })

# Output results
print("\nResults:")
if not results:
    print("No Short positions found for OP or ZEC with matching open/close orders.")
else:
    for result in results:
        print(f"{result['symbol']}: Order Size: {result['order_size']}, PNL: {result['pnl']:.4f}")