from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime

# Configuration for exchange connection
thisSubAcct = 'five'  # Sub-account identifier for Phemex exchange
coin = 'CAKE'          # Trading pair base currency (Jupiter token)
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)  # Convert to Phemex format (e.g., JUP/USDT:USDT)
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)  # Initialize exchange object

# Define time range for fetching trades and orders (Feb 25-28, 2025)
start_date = datetime(2025, 2, 25, 0, 0, 0, 0)  # Start at midnight UTC
end_date = datetime(2025, 2, 28, 23, 59, 59)    # End just before midnight UTC
start_timestamp = int(start_date.timestamp() * 1000)  # Convert to milliseconds
end_timestamp = int(end_date.timestamp() * 1000)

# Parameters for fetching trade history from Phemex API
params_fetchMyTrades = {
    'symbol': symbol_phemex,  # Specific trading pair
    'currency': 'USDT',       # Filter trades settled in USDT
    'ordType': '',            # No specific order type filter
    'start': start_timestamp, # Start of time range
    'offset': 0,              # Start at first entry (pagination offset)
    'limit': 200,             # Max 200 trades per fetch
    'withCount': ''           # Include total trade count (optional)
}
all_trades = exchange.fetch_my_trades(params=params_fetchMyTrades)  # Fetch trade history
all_orders = exchange.fetch_closed_orders(symbol=symbol_phemex, since=start_timestamp, limit=1000) # Fetch closed orders

# Initialize data structures for position tracking
position_data = {}  # Store position data by symbol
used_trades = set()  # Track trade IDs to avoid duplicates
results = []        # Store results for each closed position
position_count = 0  # Counter for positions

# Function to find trades matching a specific order
def find_trades_for_orders(order, trades, used_trades):
    matched_trades = []
    for trade in trades:
        if trade['info']['orderId'] == order['info']['orderId'] and trade['id'] not in used_trades:
            matched_trades.append(trade)
    return matched_trades

# Process each closed order
for order in all_orders:
    if order['symbol'] == symbol_phemex:
        symbol = order['symbol']
        qty = order['amount']
        price = order['price']
        side = order['side']
        timestamp = order['timestamp']
        order_id = order['info']['orderId']

        # Initialize position data if not already present
        if symbol not in position_data:
            position_data[symbol] = {
                'position_opens': [],
                'position_closes': [],
                'current_open_qty': 0,
                'position_type': None
            }
        pos = position_data[symbol]
        status = "Open"
        action = "No Action"

        # Update position based on order side (buy/sell)
        if side == 'buy':
            if pos['current_open_qty'] == 0:
                pos['position_type'] = 'Long'
                action = f"Created new long position for {symbol}"
                position_count += 1
            pos['current_open_qty'] += qty
            pos['position_opens'].append(order)
        elif side == 'sell':
            if pos['current_open_qty'] == 0:
                pos['position_type'] = 'Short'
                action = f"Created new short position for {symbol}"
                position_count += 1
            pos['current_open_qty'] -= qty
            pos['position_closes'].append(order)

        # Find and process trades matching the order
        matched_trades = find_trades_for_orders(order, all_trades, used_trades)

        for trade in matched_trades:
            used_trades.add(trade['id'])

            # Calculate PNL for long and short positions
            if pos['position_type'] == 'Long' and side == 'sell':
                pnl = (trade['price'] - pos['position_opens'][0]['price']) * trade['amount']
                fee = trade['fee']['cost']
            elif pos['position_type'] == 'Short' and side == 'buy':
                pnl = (pos['position_opens'][0]['price'] - trade['price']) * trade['amount']
                fee = trade['fee']['cost']

        # Check if position is closed
        if abs(pos['current_open_qty']) < 0.0001 and pos['position_type'] is not None:
            status = "Closed"
            action = f"Closed {pos['position_type']} position for {symbol}"
            pnl_total = 0
            # Calculate total PNL for the position
            for open_order in pos['position_opens']:
                for close_order in pos['position_closes']:
                    trades_for_open = find_trades_for_orders(open_order, all_trades, set())
                    trades_for_close = find_trades_for_orders(close_order, all_trades, set())

                    for open_trade in trades_for_open:
                        for close_trade in trades_for_close:
                            if open_trade['id'] == close_trade['id']:
                                if pos['position_type'] == 'Long':
                                    pnl = (close_trade['price'] - open_trade['price']) * close_trade['amount']
                                elif pos['position_type'] == 'Short':
                                    pnl = (open_trade['price'] - close_trade['price']) * close_trade['amount']
                                pnl_total += pnl

            # Store position results
            results.append({
                'symbol': symbol,
                'order_size': abs(pos['current_open_qty']),
                'pnl': pnl_total,
                'position_type': pos['position_type'],
                'open_time': min(o['timestamp'] for o in pos['position_opens']),
                'close_time': max(c['timestamp'] for c in pos['position_closes'])
            })
            # Reset position data and used trades
            pos['position_opens'] = []
            pos['position_closes'] = []
            pos['current_open_qty'] = 0
            pos['position_type'] = None
            used_trades.clear()
        else:
            action = f"Partially closed {pos['position_type']} position for {symbol}"

        # Print order processing details
        print(f"Order: {order['side']} {order['info'].get('ordType')} Qty: {qty}, Timestamp: {order['timestamp']}")
        print(f"  Size: {pos['current_open_qty']:.2f}")
        print(f"  Status: {status}")
        print(f"  Action: {action}")
        print(f"  Position Type: {pos['position_type'] or 'Not Set'}")
        print(f"  Position Count: {position_count}")
        print("---")

# Print overall trades results
print("\nTrades Results:")
counter = 1
for result in results:
    print(f"{counter}.) {result['symbol']} ({result['position_type']}), Open: {result['open_time']}, Close: {result['close_time']}, "
          f"Size: {result['order_size']}, Realized PNL: {result['pnl']:.4f} USDT")
    counter += 1