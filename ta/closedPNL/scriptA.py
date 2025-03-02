import json

# Load JSON data from files
with open('D:/_/gitRepos/phoenixRisen/ta/closedPNL/trades.json', 'r') as trades_file:
    trades = json.loads(trades_file.read())
with open('D:/_/gitRepos/phoenixRisen/ta/closedPNL/orders.json', 'r') as orders_file:
    orders = json.loads(orders_file.read())

# Define constants
symbol = 'OP/USDT:USDT'

# Sort orders by timestamp (only for sequence, not matching)
sorted_orders = sorted(orders, key=lambda x: x['timestamp'])

# Initialize position tracking
current_open_qty = 0
position_opens = []
position_closes = []
position_count = 0
results = []

print("\nProcessing OP orders:")

# Helper function to find trades matching a list of orders
def find_trades_for_orders(order_list, side):
    matched_trades = []
    for order in order_list:
        order_qty = float(order['info']['orderQtyRq'])  # Original order size
        filled_qty = float(order['filled'])             # Total filled quantity
        accumulated_qty = 0.0
        
        for trade in trades:
            if (trade['symbol'] == symbol and
                trade['side'] == side and
                float(trade['info']['orderQtyRq']) == order_qty and  # Match order size
                trade not in matched_trades):                    # Avoid reusing trades
                trade_qty = float(trade['amount'])               # Trade executed quantity
                trade_price = float(trade['price'])              # Trade execution price
                order_price = float(order['info']['execPriceRp']) if 'execPriceRp' in order['info'] else float(order['price'])
                
                # Ensure price alignment and quantity fit
                if abs(trade_price - order_price) < 0.0001 and accumulated_qty < filled_qty:
                    matched_trades.append(trade)
                    accumulated_qty += trade_qty
                    if accumulated_qty >= filled_qty:
                        break  # Stop once order is fully matched
    
    return matched_trades

# Process each order
for order in sorted_orders:
    qty = float(order['filled'])
    action = ""
    status = "Open"
    
    # Open Short: Sell order with ordType '1'
    if order['side'] == 'sell' and order['info'].get('ordType') == '1':
        if current_open_qty == 0:
            action = "Created new position"
            position_count += 1
        else:
            action = "Added to existing position"
        position_opens.append(order)
        current_open_qty += qty
    
    # Close Short: Buy order with ordType '2' or '3'
    elif order['side'] == 'buy' and order['info'].get('ordType') in ['2', '3']:
        position_closes.append(order)
        current_open_qty -= qty
        if current_open_qty <= 0:
            action = "Closed position"
            status = "Closed"
            
            # Calculate PNL
            total_open_qty = sum(float(o['filled']) for o in position_opens)
            total_close_qty = sum(float(c['filled']) for c in position_closes)
            
            if total_open_qty == total_close_qty and total_open_qty > 0:
                open_trades = find_trades_for_orders(position_opens, 'sell')
                close_trades = find_trades_for_orders(position_closes, 'buy')
                
                if open_trades and close_trades:
                    # Calculate average prices and fees
                    open_avg = sum(float(t['price']) * float(t['amount']) for t in open_trades) / total_open_qty
                    close_avg = sum(float(t['price']) * float(t['amount']) for t in close_trades) / total_close_qty
                    total_fee = (sum(float(t['fee']['cost']) for t in open_trades if t['fee']) +
                                 sum(float(t['fee']['cost']) for t in close_trades if t['fee']))
                    gross_pnl = (open_avg - close_avg) * total_open_qty
                    pnl = gross_pnl - total_fee
                    
                    # Store result
                    results.append({
                        'order_size': total_open_qty,
                        'pnl': pnl
                    })
            
            # Reset for next position
            position_opens = []
            position_closes = []
            current_open_qty = 0
        else:
            action = "Partially closed position"
    
    # Print order details
    print(f"Order: {order['side']} {order['info'].get('ordType')} Qty: {qty}, Timestamp: {order['timestamp']}")
    print(f"  Size: {current_open_qty:.1f}")
    print(f"  Status: {status}")
    print(f"  Action: {action}")
    print(f"  Position Count: {position_count}")
    if status == "Closed" and 'pnl' in locals():
        print(f"  PNL: {pnl:.5f}")
    print("---")

# Output final results
print("\nResults:")
for result in results:
    print(f"OP: Order Size: {result['order_size']}, PNL: {result['pnl']:.5f}")