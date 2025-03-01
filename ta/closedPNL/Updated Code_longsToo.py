from datetime import datetime

# Hardcoded OP orders
op_orders = [
    {'symbol': 'INJ/USDT:USDT', 'side': 'buy', 'info': {'ordType': '1'}, 'filled': 7.7, 'timestamp': 1740602437407},
    {'symbol': 'INJ/USDT:USDT', 'side': 'sell', 'info': {'ordType': '2'}, 'filled': 7.7, 'timestamp': 1740602437623},
    {'symbol': 'INJ/USDT:USDT', 'side': 'buy', 'info': {'ordType': '1'}, 'filled': 7.4, 'timestamp': 1740603034315},
    {'symbol': 'INJ/USDT:USDT', 'side': 'sell', 'info': {'ordType': '2'}, 'filled': 7.4, 'timestamp': 1740603034527}
]

# Hardcoded OP trades with execQtyRq
op_trades = [
  {'symbol': 'INJ/USDT:USDT', 'timestamp': 1740602437412, 'amount': 7.7, 'side': 'buy', 'price': 12.828, 'fee': {'cost': 0.05926536, 'rate': 0.0006}},
    {'symbol': 'INJ/USDT:USDT', 'timestamp': 1740602737356, 'amount': 7.7, 'side': 'sell', 'price': 12.9, 'fee': {'cost': 0.009933, 'rate': 0.0001}},
    {'symbol': 'INJ/USDT:USDT', 'timestamp': 1740603034321, 'amount': 7.4, 'side': 'buy', 'price': 12.969, 'fee': {'cost': 0.05758236, 'rate': 0.0006}},
    {'symbol': 'INJ/USDT:USDT', 'timestamp': 1740604056224, 'amount': 7.4, 'side': 'sell', 'price': 13.066, 'fee': {'cost': 0.00966884, 'rate': 0.0001}}
]

# Process OP orders
symbol = 'INJ/USDT:USDT'
sorted_orders = sorted(op_orders, key=lambda x: x['timestamp'])

current_open_qty = 0
position_opens = []
position_closes = []
position_count = 0
results = []
position_type = None

print("\nProcessing OP orders:")
for order in sorted_orders:
    qty = float(order['filled'])
    action = ""
    ord_type = order['info'].get('ordType', '')

    # Determine position type if not set
    if position_type is None and ord_type == '1':
        if order['side'] == 'sell':
            position_type = 'Short'
        elif order['side'] == 'buy':
            position_type = 'Long'
        if position_type:
            if current_open_qty == 0:
                action = "Created new position"
                position_count += 1
            else:
                action = "Added to existing position"
            position_opens.append(order)
            current_open_qty += qty
            status = "Open"
    elif position_type == 'Short':
        if order['side'] == 'sell' and ord_type == '1':  # Open Short
            if current_open_qty == 0:
                action = "Created new position"
                position_count += 1
            else:
                action = "Added to existing position"
            position_opens.append(order)
            current_open_qty += qty
            status = "Open"
        elif order['side'] == 'buy' and ord_type in ['2', '3']:  # Close Short
            position_closes.append(order)
            current_open_qty -= qty
            if current_open_qty <= 0:
                action = "Closed position"
                status = "Closed"
                
                # Calculate PNL
                total_open_qty = sum(float(o['filled']) for o in position_opens)
                total_close_qty = sum(float(c['filled']) for c in position_closes)
                
                if total_open_qty == total_close_qty and total_open_qty > 0:
                    open_trades = [t for t in op_trades if t['symbol'] == symbol and t['side'] == 'sell' and any(abs(t['timestamp'] - o['timestamp']) < 1000 for o in position_opens)]
                    close_trades = [t for t in op_trades if t['symbol'] == symbol and t['side'] == 'buy' and any(abs(t['timestamp'] - c['timestamp']) < 1000 for c in position_closes)]
                    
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
                        gross_pnl = (open_avg - close_avg) * total_open_qty  # Short: sell high, buy low
                        
                        print(f"  Open Avg Price: {open_avg:.5f}")
                        print(f"  Close Avg Price: {close_avg:.5f}")
                        print(f"  Total Fee: {total_fee:.5f}")
                        print(f"  Gross PNL: {gross_pnl:.5f}")
                        
                        pnl = gross_pnl - total_fee
                        results.append({
                            'order_size': total_open_qty,
                            'pnl': pnl,
                            'position_type': position_type
                        })
                
                # Reset for next position
                position_opens = []
                position_closes = []
                current_open_qty = 0
                position_type = None
            else:
                action = "Partially closed position"
                status = "Open"
    elif position_type == 'Long':
        if order['side'] == 'buy' and ord_type == '1':  # Open Long
            if current_open_qty == 0:
                action = "Created new position"
                position_count += 1
            else:
                action = "Added to existing position"
            position_opens.append(order)
            current_open_qty += qty
            status = "Open"
        elif order['side'] == 'sell' and ord_type in ['2', '3']:  # Close Long
            position_closes.append(order)
            current_open_qty -= qty
            if current_open_qty <= 0:
                action = "Closed position"
                status = "Closed"
                
                # Calculate PNL
                total_open_qty = sum(float(o['filled']) for o in position_opens)
                total_close_qty = sum(float(c['filled']) for c in position_closes)
                
                if total_open_qty == total_close_qty and total_open_qty > 0:
                    open_trades = [t for t in op_trades if t['symbol'] == symbol and t['side'] == 'buy' and any(abs(t['timestamp'] - o['timestamp']) < 1000 for o in position_opens)]
                    close_trades = [t for t in op_trades if t['symbol'] == symbol and t['side'] == 'sell' and any(abs(t['timestamp'] - c['timestamp']) < 1000 for c in position_closes)]
                    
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
                        gross_pnl = (close_avg - open_avg) * total_open_qty  # Long: buy low, sell high
                        
                        print(f"  Open Avg Price: {open_avg:.5f}")
                        print(f"  Close Avg Price: {close_avg:.5f}")
                        print(f"  Total Fee: {total_fee:.5f}")
                        print(f"  Gross PNL: {gross_pnl:.5f}")
                        
                        pnl = gross_pnl - total_fee
                        results.append({
                            'order_size': total_open_qty,
                            'pnl': pnl,
                            'position_type': position_type
                        })
                
                # Reset for next position
                position_opens = []
                position_closes = []
                current_open_qty = 0
                position_type = None
            else:
                action = "Partially closed position"
                status = "Open"
    else:
        status = "Skipped"
        action = "Invalid order for current state"

    print(f"Order: {order['side']} {ord_type} Qty: {qty}, Timestamp: {order['timestamp']}")
    print(f"  Size: {current_open_qty:.1f}")
    print(f"  Status: {status}")
    print(f"  Action: {action}")
    print(f"  Position Type: {position_type or 'Not Set'}")
    print(f"  Position Count: {position_count}")
    if status == "Closed":
        print(f"  PNL: {pnl:.5f}")
    print("---")

# Output final results
print("\nResults:")
for result in results:
    print(f"OP ({result['position_type']}): Order Size: {result['order_size']}, PNL: {result['pnl']:.5f}")