from datetime import datetime

# Hardcoded OP orders
op_orders = [
    {'symbol': 'OP/USDT:USDT', 'side': 'sell', 'info': {'ordType': '1'}, 'filled': 87.4, 'timestamp': 1740604848328},
    {'symbol': 'OP/USDT:USDT', 'side': 'buy', 'info': {'ordType': '3'}, 'filled': 87.4, 'timestamp': 1740604870164},
    {'symbol': 'OP/USDT:USDT', 'side': 'sell', 'info': {'ordType': '1'}, 'filled': 84.1, 'timestamp': 1740604877304},
    {'symbol': 'OP/USDT:USDT', 'side': 'buy', 'info': {'ordType': '2'}, 'filled': 84.1, 'timestamp': 1740604891924},
    {'symbol': 'OP/USDT:USDT', 'side': 'sell', 'info': {'ordType': '1'}, 'filled': 92.4, 'timestamp': 1740606631202},
    {'symbol': 'OP/USDT:USDT', 'side': 'sell', 'info': {'ordType': '1'}, 'filled': 92.4, 'timestamp': 1740606632202},
    {'symbol': 'OP/USDT:USDT', 'side': 'buy', 'info': {'ordType': '3'}, 'filled': 184.8, 'timestamp': 1740607165226}
]

# Hardcoded OP trades with execQtyRq
op_trades = [
    {'symbol': 'OP/USDT:USDT', 'timestamp': 1740604848333, 'amount': 87.4, 'side': 'sell', 'price': 1.1308, 'fee': {'cost': 0.05929915, 'rate': 0.0006}},
    {'symbol': 'OP/USDT:USDT', 'timestamp': 1740604870172, 'amount': 87.4, 'side': 'buy', 'price': 1.1374, 'fee': {'cost': 0.05964526, 'rate': 0.0006}},
    {'symbol': 'OP/USDT:USDT', 'timestamp': 1740604877308, 'amount': 84.1, 'side': 'sell', 'price': 1.1373, 'fee': {'cost': 0.05738816, 'rate': 0.0006}},
    {'symbol': 'OP/USDT:USDT', 'timestamp': 1740604891924, 'amount': 84.1, 'side': 'buy', 'price': 1.1356, 'fee': {'cost': 0.0095504, 'rate': 0.0001}},
    {'symbol': 'OP/USDT:USDT', 'timestamp': 1740606631209, 'amount': 92.4, 'side': 'sell', 'price': 1.1294, 'fee': {'cost': 0.06261394, 'rate': 0.0006}},
    {'symbol': 'OP/USDT:USDT', 'timestamp': 1740606632208, 'amount': 14.8, 'side': 'sell', 'price': 1.1293, 'fee': {'cost': 0.01002818, 'rate': 0.0006}},
    {'symbol': 'OP/USDT:USDT', 'timestamp': 1740606632208, 'amount': 77.6, 'side': 'sell', 'price': 1.1294, 'fee': {'cost': 0.05258486, 'rate': 0.0006}},
    {'symbol': 'OP/USDT:USDT', 'timestamp': 1740607165233, 'amount': 14.8, 'side': 'buy', 'price': 1.1474, 'fee': {'cost': 0.01018891, 'rate': 0.0006}},
    {'symbol': 'OP/USDT:USDT', 'timestamp': 1740607165233, 'amount': 170.0, 'side': 'buy', 'price': 1.1473, 'fee': {'cost': 0.1170246, 'rate': 0.0006}}
]

# Process OP orders
symbol = 'OP/USDT:USDT'
sorted_orders = sorted(op_orders, key=lambda x: x['timestamp'])

current_open_qty = 0
position_opens = []
position_closes = []
position_count = 0
results = []

print("\nProcessing OP orders:")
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