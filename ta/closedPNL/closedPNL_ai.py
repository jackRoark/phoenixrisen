from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *  # Custom exchange utility functions (assumed provided by user)
from datetime import datetime

# Configuration for exchange connection
thisSubAcct = 'five'  # Sub-account identifier for Phemex exchange
coin = 'JUP'  # Trading pair base currency (Jupiter token)
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)  # Convert TradingView symbol to Phemex format (e.g., JUP/USDT:USDT)
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)  # Initialize exchange object for the specified sub-account

# Define the time range for fetching trades and orders (Feb 25-28, 2025)
start_date = datetime(2025, 2, 25, 0, 0, 0, 0)  # Start at midnight UTC
end_date = datetime(2025, 2, 28, 23, 59, 59)    # End just before midnight UTC
start_timestamp = int(start_date.timestamp() * 1000)  # Convert to milliseconds for API
end_timestamp = int(end_date.timestamp() * 1000)

# Parameters for fetching trade history from Phemex API
params_fetchMyTrades = {
    'symbol': symbol_phemex,  # Specific trading pair (e.g., JUP/USDT:USDT)
    'currency': 'USDT',       # Filter trades settled in USDT
    'ordType': '',            # No specific order type filter (all types included)
    'start': start_timestamp, # Start of time range
    'offset': 0,              # Start at first entry (pagination offset)
    'limit': 200,             # Max 200 trades per fetch (adjustable based on API limits)
    'withCount': ''           # Include count of total trades (optional)
}
all_trades = exchange.fetch_my_trades(params=params_fetchMyTrades)  # Fetch trade history

# Parameters for fetching closed orders from Phemex API
params_fetchedClosedOrders = {
    'currency': 'USDT',       # USDT-settled orders
    'ordStatus': '7',         # Fetch only closed orders (status code 7)
    'ordType': '',            # No type filter (market, limit, etc.)
    'start': start_timestamp, # Same time range as trades
    'offset': 0,              # Start at first entry
    'limit': 200              # Max 200 orders per fetch
}
all_orders = exchange.fetchClosedOrders(symbol_phemex, params=params_fetchedClosedOrders)  # Fetch closed orders

# Extract unique symbols from orders for multi-symbol processing
symbols = list(set(order['symbol'] for order in all_orders))

# Initialize position tracking dictionary for each symbol
# - 'current_open_qty': Tracks net open quantity (positive for long, negative for short)
# - 'position_opens': List of opening orders (buy for long, sell for short)
# - 'position_closes': List of closing orders (sell for long, buy for short)
# - 'position_type': 'Long' or 'Short' to dictate PNL logic
# - 'realized_pnl': Cumulative PNL for partial and full closures
position_data = {symbol: {'current_open_qty': 0, 'position_opens': [], 'position_closes': [], 'position_type': None, 'realized_pnl': 0.0} for symbol in symbols}
results = []  # Store completed position PNLs for final reporting
position_count = 0  # Track total number of opened positions across symbols

def find_trades_for_orders(symbol, order_list, side, used_trades, limit_qty=None):
    """
    Match executed trades to a list of orders for a given symbol and side (buy/sell).
    
    Args:
        symbol (str): Trading pair (e.g., 'ZEC/USDT:USDT')
        order_list (list): List of orders to match trades against
        side (str): 'buy' or 'sell' to filter trades
        used_trades (set): Set of trade IDs already matched (prevents reuse)
        limit_qty (float, optional): Max quantity to match (default: total order qty)
    
    Returns:
        list: List of matched trade dictionaries
    
    Why: This function ensures trades are matched to orders in chronological order, respecting
    the total filled quantity of the orders. The 'limit_qty' parameter allows partial matching
    for PNL calculations during open positions, avoiding over-matching beyond closed qty.
    """
    matched_trades = []
    total_order_qty = sum(float(order['filled']) for order in order_list) if limit_qty is None else limit_qty
    accumulated_qty = 0
    for trade in all_trades:
        if (trade['symbol'] == symbol and trade['side'] == side and trade['id'] not in used_trades):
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
    used_trades = set()  # Track used trade IDs per symbol to avoid double-counting
    print(f"\n--- Processing {symbol} ---")
    symbol_orders = [order for order in all_orders if order['symbol'] == symbol]  # Filter orders for this symbol
    sorted_orders = sorted(symbol_orders, key=lambda x: x['timestamp'])  # Process chronologically
    pos = position_data[symbol]  # Reference to this symbol's position data
    
    for order in sorted_orders:
        qty = float(order['filled'])  # Convert filled qty to float for precision
        action = ""  # Describes the action taken (e.g., "Created new short position")
        status = "Open"  # Default status unless closed
        
        # Initial position opening: First buy (long) or sell (short) with ordType '1' (market) or '3' (stop)
        if pos['position_type'] is None and order['info'].get('ordType') in ['1', '3']:
            pos['position_type'] = 'Long' if order['side'] == 'buy' else 'Short'
            action = f"Created new {'long' if pos['position_type'] == 'Long' else 'short'} position for {symbol}"
            position_count += 1
            pos['position_opens'].append(order)
            pos['current_open_qty'] += qty if pos['position_type'] == 'Long' else -qty  # Long: +qty, Short: -qty
            # Why: Only '1' (market) or '3' (stop) orders open positions, ensuring we track intentional entries
        
        # Long position handling
        elif pos['position_type'] == 'Long':
            if order['side'] == 'buy' and order['info'].get('ordType') in ['1', '3']:
                action = f"Added to existing long position for {symbol}"
                pos['position_opens'].append(order)
                pos['current_open_qty'] += qty  # Increase open qty for additional buys
                # Why: Allows averaging into a long position with multiple buys
            elif order['side'] == 'sell' and order['info'].get('ordType') in ['2', '3']:
                pos['position_closes'].append(order)
                pos['current_open_qty'] -= qty  # Decrease open qty for sells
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
                if abs(pos['current_open_qty']) < 0.0001:  # Handle floating-point precision
                    action = f"Closed long position for {symbol}"
                    status = "Closed"
                    total_open_qty = sum(float(o['filled']) for o in pos['position_opens'])
                    total_close_qty = sum(float(c['filled']) for c in pos['position_closes'])
                    temp_used = set()  # Reset to match all trades
                    open_trades = find_trades_for_orders(symbol, pos['position_opens'], 'buy', temp_used)
                    close_trades = find_trades_for_orders(symbol, pos['position_closes'], 'sell', temp_used)
                    print(f"{symbol} closing: {len(open_trades)} open trades, {len(close_trades)} close trades")
                    if open_trades and close_trades and abs(total_open_qty - total_close_qty) < 0.0001:
                        # Why: Check qty match with tolerance to handle precision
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
                    pos['position_opens'] = []
                    pos['position_closes'] = []
                    pos['current_open_qty'] = 0
                    pos['position_type'] = None
                else:
                    action = f"Partially closed long position for {symbol}"
                # Why: Tracks partial PNL for longs, closes when qty hits 0, resets state
        
        # Short position handling
        elif pos['position_type'] == 'Short':
            if order['side'] == 'sell' and order['info'].get('ordType') in ['1', '3']:
                action = f"Added to existing short position for {symbol}"
                pos['position_opens'].append(order)
                pos['current_open_qty'] -= qty  # Increase short exposure
            elif order['side'] == 'buy' and order['info'].get('ordType') in ['2', '3']:
                pos['position_closes'].append(order)
                pos['current_open_qty'] += qty  # Reduce short exposure
                closed_qty_so_far = sum(float(c['filled']) for c in pos['position_closes'])
                temp_used = set(used_trades)
                open_trades_so_far = find_trades_for_orders(symbol, pos['position_opens'], 'sell', temp_used, closed_qty_so_far)
                close_trades_so_far = find_trades_for_orders(symbol, pos['position_closes'], 'buy', temp_used, closed_qty_so_far)
                if open_trades_so_far and close_trades_so_far:
                    open_avg = sum(t['price'] * t['amount'] for t in open_trades_so_far) / sum(t['amount'] for t in open_trades_so_far)
                    close_avg = sum(t['price'] * t['amount'] for t in close_trades_so_far) / sum(t['amount'] for t in close_trades_so_far)
                    total_fee_so_far = sum(float(t['fee']['cost']) for t in open_trades_so_far + close_trades_so_far)
                    delta = open_avg - close_avg  # Short: profit when sell > buy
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
                    pos['position_opens'] = []
                    pos['position_closes'] = []
                    pos['current_open_qty'] = 0
                    pos['position_type'] = None
                else:
                    action = f"Partially closed short position for {symbol}"
                # Why: Tracks short PNL incrementally, closes when qty hits 0, ensures fresh trade matching

        # Final status check to catch any precision edge cases
        if abs(pos['current_open_qty']) < 0.0001 and pos['position_type'] is not None:
            status = "Closed"
            # Why: Ensures status reflects closure even if closure block resets state first
        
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