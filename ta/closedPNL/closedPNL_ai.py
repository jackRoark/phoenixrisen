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

# Parameters for fetching closed orders from Phemex API
params_fetchedClosedOrders = {
    'currency': 'USDT',       # USDT-settled orders
    'ordStatus': '7',         # Fetch only closed orders (status code 7)
    'ordType': '',            # No type filter
    'start': start_timestamp, # Same time range as trades
    'offset': 0,              # Start at first entry
    'limit': 200              # Max 200 orders per fetch
}
all_orders = exchange.fetchClosedOrders(
    symbol_phemex, 
    params=params_fetchedClosedOrders)  # Fetch closed orders

# Extract unique symbols from orders for multi-symbol processing
symbols = list(set(order['symbol'] for order in all_orders))

# Initialize position tracking per symbol
position_data = {symbol: {'current_open_qty': 0, 'position_opens': [], 'position_closes': [], 'position_type': None, 'realized_pnl': 0.0} for symbol in symbols}
results = []  # Store completed position PNLs for final reporting
position_count = 0  # Track total number of opened positions

def find_trades_for_orders(symbol, order_list, side, used_trades, limit_qty=None):
    """
    Match executed trades to orders for a given symbol and side.
    Matches based on symbol, side, and quantity instead of relying on order IDs or timestamps.
    """
    matched_trades = []
    total_order_qty = sum(float(order['filled']) for order in order_list) if limit_qty is None else limit_qty
    accumulated_qty = 0
    
    # Sort orders to process them in a structured manner
    sorted_orders = sorted(order_list, key=lambda x: x['amount'], reverse=True)
    
    for order in sorted_orders:
        order_qty = float(order['filled'])
        order_side = 'buy' if order['side'] == '1' else 'sell'
        
        for trade in all_trades:
            if (
                trade['symbol'] == symbol 
                and trade['side'] == side 
                and trade['id'] not in used_trades 
                and accumulated_qty < total_order_qty  # Stop when matched quantity is sufficient
            ):
                matched_trades.append(trade)
                accumulated_qty += trade['amount']
                used_trades.add(trade['id'])
                print(f"Matched trade {trade['id']} for {symbol}, qty: {trade['amount']}, price: {trade['price']}")
                
                if accumulated_qty >= total_order_qty:
                    break
    
    if accumulated_qty < total_order_qty:
        print(f"Warning: Only {accumulated_qty} matched for {symbol} {side}, needed {total_order_qty}")
    
    return matched_trades


print("\nProcessing orders for all symbols:")
for symbol in symbols:
    used_trades = set()  # Track used trade IDs per symbol, reset here for each symbol
    print(f"\n--- Processing {symbol} ---")
    symbol_orders = [order for order in all_orders if order['symbol'] == symbol]
    sorted_orders = sorted(symbol_orders, key=lambda x: x['timestamp'])  # Process in time order
    pos = position_data[symbol]
    
    for order in sorted_orders:
        qty = float(order['filled'])  # Ensure float for precision
        action = ""
        status = "Open"
        
        # Open a new position with first buy (long) or sell (short)
        if pos['position_type'] is None and order['info'].get('ordType') in ['1', '3']:
            pos['position_type'] = 'Long' if order['side'] == 'buy' else 'Short'
            action = f"Created new {'long' if pos['position_type'] == 'Long' else 'short'} position for {symbol}"
            position_count += 1
            pos['position_opens'].append(order)
            pos['current_open_qty'] += qty if pos['position_type'] == 'Long' else -qty
            # Why: Only market ('1') or stop ('3') orders initiate positions, setting direction
        
        # Long position logic
        elif pos['position_type'] == 'Long':
            if order['side'] == 'buy' and order['info'].get('ordType') in ['1', '3']:
                action = f"Added to existing long position for {symbol}"
                pos['position_opens'].append(order)
                pos['current_open_qty'] += qty
                # Why: Allows averaging into a long position
            elif order['side'] == 'sell' and order['info'].get('ordType') in ['2', '3']:
                pos['position_closes'].append(order)
                pos['current_open_qty'] -= qty
                closed_qty_so_far = sum(float(c['filled']) for c in pos['position_closes'])
                temp_used = set(used_trades)
                open_trades_so_far = find_trades_for_orders(symbol, pos['position_opens'], 'buy', temp_used, closed_qty_so_far)
                close_trades_so_far = find_trades_for_orders(symbol, pos['position_closes'], 'sell', temp_used, closed_qty_so_far)
                if open_trades_so_far and close_trades_so_far:
                    open_avg = sum(t['price'] * t['amount'] for t in open_trades_so_far) / sum(t['amount'] for t in open_trades_so_far)
                    close_avg = sum(t['price'] * t['amount'] for t in close_trades_so_far) / sum(t['amount'] for t in close_trades_so_far)
                    total_fee_so_far = sum(float(t['fee']['cost']) for t in open_trades_so_far + close_trades_so_far)
                    delta = close_avg - open_avg  # Long: profit when sell > buy
                    gross_pnl = delta * closed_qty_so_far
                    pos['realized_pnl'] = gross_pnl - total_fee_so_far
                    print(f"  PNL Total so far: {pos['realized_pnl']:.4f} USDT")
                    print(f"  Delta (sell - buy): {delta:.4f}")
                if abs(pos['current_open_qty']) < 0.0001:
                    action = f"Closed long position for {symbol}"
                    status = "Closed"
                    total_open_qty = sum(float(o['filled']) for o in pos['position_opens'])
                    total_close_qty = sum(float(c['filled']) for c in pos['position_closes'])
                    temp_used = set()  # Fresh set for closure
                    open_trades = find_trades_for_orders(symbol, pos['position_opens'], 'buy', temp_used)
                    close_trades = find_trades_for_orders(symbol, pos['position_closes'], 'sell', temp_used)
                    print(f"{symbol} closing: {len(open_trades)} open trades, {len(close_trades)} close trades")
                    if open_trades and close_trades and abs(total_open_qty - total_close_qty) < 0.0001:
                        open_avg = sum(t['price'] * t['amount'] for t in open_trades) / sum(t['amount'] for t in open_trades)
                        close_avg = sum(t['price'] * t['amount'] for t in close_trades) / sum(t['amount'] for t in close_trades)
                        total_fee = sum(float(t['fee']['cost']) for t in open_trades + close_trades)
                        delta = close_avg - open_avg
                        gross_pnl = delta * total_open_qty
                        pnl = gross_pnl - total_fee
                        pos['realized_pnl'] = pnl
                        print(f"  Final PNL Total: {pos['realized_pnl']:.4f} USDT")
                        print(f"  Final Delta (sell - buy): {delta:.4f}")
                        results.append({
                            'symbol': symbol,
                            'order_size': total_open_qty,
                            'pnl': pnl,
                            'position_type': 'Long',
                            'open_time': min(o['timestamp'] for o in pos['position_opens']),
                            'close_time': max(c['timestamp'] for c in pos['position_closes'])
                        })
                    # Reset all state including used_trades after closure
                    pos['position_opens'] = []
                    pos['position_closes'] = []
                    pos['current_open_qty'] = 0
                    pos['position_type'] = None
                    used_trades.clear()  # Reset trade IDs for next position
                else:
                    action = f"Partially closed long position for {symbol}"
        
        # Short position logic
        elif pos['position_type'] == 'Short':
            if order['side'] == 'sell' and order['info'].get('ordType') in ['1', '3']:
                action = f"Added to existing short position for {symbol}"
                pos['position_opens'].append(order)
                pos['current_open_qty'] -= qty
            elif order['side'] == 'buy' and order['info'].get('ordType') in ['2', '3']:
                pos['position_closes'].append(order)
                pos['current_open_qty'] += qty
                closed_qty_so_far = sum(float(c['filled']) for c in pos['position_closes'])
                temp_used = set(used_trades)
                open_trades_so_far = find_trades_for_orders(symbol, pos['position_opens'], 'sell', temp_used, closed_qty_so_far)
                close_trades_so_far = find_trades_for_orders(symbol, pos['position_closes'], 'buy', temp_used, closed_qty_so_far)
                if open_trades_so_far and close_trades_so_far:
                    open_avg = sum(t['price'] * t['amount'] for t in open_trades_so_far) / sum(t['amount'] for t in open_trades_so_far)
                    close_avg = sum(t['price'] * t['amount'] for t in close_trades_so_far) / sum(t['amount'] for t in close_trades_so_far)
                    total_fee_so_far = sum(float(t['fee']['cost']) for t in open_trades_so_far + close_trades_so_far)
                    delta = open_avg - close_avg
                    gross_pnl = delta * closed_qty_so_far
                    pos['realized_pnl'] = gross_pnl - total_fee_so_far
                    print(f"  PNL Total so far: {pos['realized_pnl']:.4f} USDT")
                    print(f"  Delta (sell - buy): {delta:.4f}")
                if abs(pos['current_open_qty']) < 0.0001:
                    action = f"Closed short position for {symbol}"
                    status = "Closed"
                    total_open_qty = sum(float(o['filled']) for o in pos['position_opens'])
                    total_close_qty = sum(float(c['filled']) for c in pos['position_closes'])
                    temp_used = set()
                    open_trades = find_trades_for_orders(symbol, pos['position_opens'], 'sell', temp_used)
                    close_trades = find_trades_for_orders(symbol, pos['position_closes'], 'buy', temp_used)
                    print(f"{symbol} closing: {len(open_trades)} open trades, {len(close_trades)} close trades")
                    if open_trades and close_trades and abs(total_open_qty - total_close_qty) < 0.0001:
                        open_avg = sum(t['price'] * t['amount'] for t in open_trades) / sum(t['amount'] for t in open_trades)
                        close_avg = sum(t['price'] * t['amount'] for t in close_trades) / sum(t['amount'] for t in close_trades)
                        total_fee = sum(float(t['fee']['cost']) for t in open_trades + close_trades)
                        delta = open_avg - close_avg
                        gross_pnl = delta * total_open_qty
                        pnl = gross_pnl - total_fee
                        pos['realized_pnl'] = pnl
                        print(f"  Final PNL Total: {pos['realized_pnl']:.4f} USDT")
                        print(f"  Final Delta (sell - buy): {delta:.4f}")
                        results.append({
                            'symbol': symbol,
                            'order_size': total_open_qty,
                            'pnl': pnl,
                            'position_type': 'Short',
                            'open_time': min(o['timestamp'] for o in pos['position_opens']),
                            'close_time': max(c['timestamp'] for c in pos['position_closes'])
                        })
                    # Reset all state including used_trades after closure
                    pos['position_opens'] = []
                    pos['position_closes'] = []
                    pos['current_open_qty'] = 0
                    pos['position_type'] = None
                    used_trades.clear()  # Reset trade IDs for next position
                else:
                    action = f"Partially closed short position for {symbol}"

        if abs(pos['current_open_qty']) < 0.0001 and pos['position_type'] is not None:
            status = "Closed"

        print(f"Order: {order['side']} {order['info'].get('ordType')} Qty: {qty}, Timestamp: {order['timestamp']}")
        print(f"  Size: {pos['current_open_qty']:.2f}")
        print(f"  Status: {status}")
        print(f"  Action: {action}")
        print(f"  Position Type: {pos['position_type'] or 'Not Set'}")
        print(f"  Position Count: {position_count}")
        print("---")

print("\nTrades Results:")
counter = 1
for result in results:
    print(f"{counter}.) {result['symbol']} ({result['position_type']}), Open: {result['open_time']}, Close: {result['close_time']}, "
          f"Size: {result['order_size']}, Realized PNL: {result['pnl']:.4f} USDT")
    counter += 1