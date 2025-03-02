import json

# Load JSON data from files
with open('D:/_/gitRepos/phoenixRisen/jsonReturned/list_fetchMyTrades_INJ_250301_2010.json', 'r') as trades_file:
    trades = json.loads(trades_file.read())
with open('D:/_/gitRepos/phoenixRisen/jsonReturned/fetchClosedOrders_INJ_250301_2010.json', 'r') as orders_file:
    orders = json.loads(orders_file.read())

# Define constants
symbol = 'INJ/USDT:USDT'

# Sort orders by timestamp
sorted_orders = sorted(orders, key=lambda x: x['timestamp'])

# Initialize position tracking
current_open_qty = 0
position_opens = []
position_closes = []
position_count = 0
results = []
position_type = None  # Track whether the position is Long or Short

print("\nProcessing OP orders:")

# Helper function to find trades matching a list of orders
def find_trades_for_orders(order_list, side):
    matched_trades = []
    for order in order_list:
        order_qty = float(order['info']['orderQtyRq'])
        filled_qty = float(order['filled'])
        accumulated_qty = 0.0
        
        for trade in trades:
            if (trade['symbol'] == symbol and
                trade['side'] == side and
                float(trade['info']['orderQtyRq']) == order_qty and
                trade not in matched_trades):
                trade_qty = float(trade['amount'])
                trade_price = float(trade['price'])
                order_price = float(order['info']['execPriceRp']) if 'execPriceRp' in order['info'] else float(order['price'])
                
                if abs(trade_price - order_price) < 0.0001 and accumulated_qty < filled_qty:
                    matched_trades.append(trade)
                    accumulated_qty += trade_qty
                    if accumulated_qty >= filled_qty:
                        break
    return matched_trades

# Process each order
for order in sorted_orders:
    qty = float(order['filled'])
    action = ""
    status = "Open"
    
    # Determine position type if not set
    if position_type is None:
        if order['info'].get('ordType') == '1':
            if order['side'] == 'buy':
                position_type = 'Long'
            elif order['side'] == 'sell':
                position_type = 'Short'
    
    if position_type == 'Long':
        if order['side'] == 'buy' and order['info'].get('ordType') == '1':  # Open or Add to Long
            if current_open_qty == 0:
                action = "Created new long position"
                position_count += 1
            else:
                action = "Added to existing long position"
            position_opens.append(order)
            current_open_qty += qty
        elif order['side'] == 'sell' and order['info'].get('ordType') in ['2', '3']:  # Close Long
            position_closes.append(order)
            current_open_qty -= qty
            if current_open_qty <= 0:
                action = "Closed long position"
                status = "Closed"
                
                total_open_qty = sum(float(o['filled']) for o in position_opens)
                total_close_qty = sum(float(c['filled']) for c in position_closes)
                
                if total_open_qty == total_close_qty and total_open_qty > 0:
                    open_trades = find_trades_for_orders(position_opens, 'buy')
                    close_trades = find_trades_for_orders(position_closes, 'sell')
                    
                    if open_trades and close_trades:
                        open_avg = sum(float(t['price']) * float(t['amount']) for t in open_trades) / total_open_qty
                        close_avg = sum(float(t['price']) * float(t['amount']) for t in close_trades) / total_close_qty
                        total_fee = (sum(float(t['fee']['cost']) for t in open_trades if t['fee']) +
                                     sum(float(t['fee']['cost']) for t in close_trades if t['fee']))
                        gross_pnl = (close_avg - open_avg) * total_open_qty
                        pnl = gross_pnl - total_fee
                        
                        # Enhanced result details
                        results.append({
                            'order_size': total_open_qty,
                            'pnl': pnl,
                            'position_type': 'Long',
                            'avg_entry_price': open_avg,
                            'avg_exit_price': close_avg,
                            'total_fee': total_fee
                        })
                
                position_opens = []
                position_closes = []
                current_open_qty = 0
                position_type = None
            else:
                action = "Partially closed long position"
                # Calculate PNL for partial close if desired
                if position_closes:
                    partial_close_qty = qty
                    open_trades = find_trades_for_orders(position_opens, 'buy')
                    close_trades = find_trades_for_orders([order], 'sell')
                    if open_trades and close_trades:
                        open_avg = sum(float(t['price']) * float(t['amount']) for t in open_trades) / total_open_qty
                        close_avg = sum(float(t['price']) * float(t['amount']) for t in close_trades) / partial_close_qty
                        partial_fee = sum(float(t['fee']['cost']) for t in close_trades if t['fee'])
                        partial_pnl = (close_avg - open_avg) * partial_close_qty - partial_fee
                        print(f"  Partial PNL: {partial_pnl:.5f} for {partial_close_qty} units")
    
    elif position_type == 'Short':
        if order['side'] == 'sell' and order['info'].get('ordType') == '1':  # Open Short
            if current_open_qty == 0:
                action = "Created new short position"
                position_count += 1
            else:
                action = "Added to existing short position"
            position_opens.append(order)
            current_open_qty += qty
        elif order['side'] == 'buy' and order['info'].get('ordType') in ['2', '3']:  # Close Short
            position_closes.append(order)
            current_open_qty -= qty
            if current_open_qty <= 0:
                action = "Closed short position"
                status = "Closed"
                
                total_open_qty = sum(float(o['filled']) for o in position_opens)
                total_close_qty = sum(float(c['filled']) for c in position_closes)
                
                if total_open_qty == total_close_qty and total_open_qty > 0:
                    open_trades = find_trades_for_orders(position_opens, 'sell')
                    close_trades = find_trades_for_orders(position_closes, 'buy')
                    
                    if open_trades and close_trades:
                        open_avg = sum(float(t['price']) * float(t['amount']) for t in open_trades) / total_open_qty
                        close_avg = sum(float(t['price']) * float(t['amount']) for t in close_trades) / total_close_qty
                        total_fee = (sum(float(t['fee']['cost']) for t in open_trades if t['fee']) +
                                     sum(float(t['fee']['cost']) for t in close_trades if t['fee']))
                        gross_pnl = (open_avg - close_avg) * total_open_qty
                        pnl = gross_pnl - total_fee
                        
                        results.append({
                            'order_size': total_open_qty,
                            'pnl': pnl,
                            'position_type': 'Short',
                            'avg_entry_price': open_avg,
                            'avg_exit_price': close_avg,
                            'total_fee': total_fee
                        })
                
                position_opens = []
                position_closes = []
                current_open_qty = 0
                position_type = None
            else:
                action = "Partially closed short position"
    
    # Print order details
    print(f"Order: {order['side']} {order['info'].get('ordType')} Qty: {qty}, Timestamp: {order['timestamp']}")
    print(f"  Size: {current_open_qty:.1f}")
    print(f"  Status: {status}")
    print(f"  Action: {action}")
    print(f"  Position Type: {position_type or 'Not Set'}")
    print(f"  Position Count: {position_count}")
    if status == "Closed" and 'pnl' in locals():
        print(f"  PNL: {pnl:.5f}")
    print("---")

# Output final results with enhanced details
print("\nResults:")
for result in results:
    print(f"OP ({result['position_type']}): Order Size: {result['order_size']}, PNL: {result['pnl']:.5f}, "
          f"Entry: {result['avg_entry_price']:.4f}, Exit: {result['avg_exit_price']:.4f}, Fees: {result['total_fee']:.5f}")