from datetime import datetime
import json

# Read JSON from files
with open('trades.json', 'r') as trades_file:
    op_trades = json.loads(trades_file.read())
with open('orders.json', 'r') as orders_file:
    op_orders = json.loads(orders_file.read())

# Process OP orders
symbol = 'OP/USDT:USDT'
sorted_orders = sorted(op_orders, key=lambda x: x['timestamp'])

current_open_qty = 0
position_opens = []
position_closes = []
position_count = 0
results = []

print("\nProcessing OP orders:")

# Helper function to find trades for a list of orders
def find_trades_for_orders(orders, side):
    trades = []
    for order in orders:
        order_qty = float(order['info']['orderQtyRq'])
        filled_qty = 0.0
        for trade in op_trades:
            if (trade['symbol'] == symbol and
                trade['side'] == side and
                float(trade['info']['orderQtyRq']) == order_qty and
                trade not in trades):
                trades.append(trade)
                filled_qty += float(trade['amount'])
                if filled_qty >= order_qty:
                    break
    return trades

for order in sorted_orders:
    qty = float(order['filled'])
    action = ""
    
    if order['side'] == 'sell' and order['info'].get('ordType') == '1':  # Open Short
        if current_open_qty == 0:
            action = "Created new position"
            position_count += 1
        else:
            action = "Added to existing position"
        position_opens.append(order)
        current_open_qty += qty
        status = "Open"
    elif order['side'] == 'buy' and order['info'].get('ordType') in ['2', '3']:  # Close Short
        position_closes.append(order)
        current_open_qty -= qty
        if current_open_qty <= 0:
            action = "Closed position"
            status = "Closed"
            
            # Calculate PNL with debug prints
            total_open_qty = sum(float(o['filled']) for o in position_opens)
            total_close_qty = sum(float(c['filled']) for c in position_closes)
            
            if total_open_qty == total_close_qty and total_open_qty > 0:
                open_trades = find_trades_for_orders(position_opens, 'sell')
                close_trades = find_trades_for_orders(position_closes, 'buy')
                
                if open_trades and close_trades:
                    print("  Open Trades:")
                    for t in open_trades:
                        print(f"    Qty: {t['amount']}, Price: {t['price']}, Fee: {t['fee']['cost']}")
                    print("  Close Trades:")
                    for t in close_trades:
                        print(f"    Qty: {t['amount']}, Price: {t['price']}, Fee: {t['fee']['cost']}")
                    
                    open_avg = sum(float(t['price']) * float(t['amount']) for t in open_trades) / total_open_qty
                    close_avg = sum(float(t['price']) * float(t['amount']) for t in close_trades) / total_close_qty
                    total_fee = (sum(float(t['fee']['cost']) for t in open_trades) +
                                 sum(float(t['fee']['cost']) for t in close_trades))
                    gross_pnl = (open_avg - close_avg) * total_open_qty
                    
                    print(f"  Open Avg Price: {open_avg:.5f}")
                    print(f"  Close Avg Price: {close_avg:.5f}")
                    print(f"  Total Fee: {total_fee:.5f}")
                    print(f"  Gross PNL: {gross_pnl:.5f}")
                    
                    pnl = gross_pnl - total_fee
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
            status = "Open"
    
    print(f"Order: {order['side']} {order['info'].get('ordType')} Qty: {qty}, Timestamp: {order['timestamp']}")
    print(f"  Size: {current_open_qty:.1f}")
    print(f"  Status: {status}")
    print(f"  Action: {action}")
    print(f"  Position Count: {position_count}")
    if status == "Closed":
        print(f"  PNL: {pnl:.5f}")
    print("---")

# Output final results
print("\nResults:")
for result in results:
    print(f"OP: Order Size: {result['order_size']}, PNL: {result['pnl']:.5f}")