from datetime import datetime
import json
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ta/closedPNL'))
print(str(Path(__file__).resolve().parents[2] / 'ta/closedPNL'))
json_file_path = str(Path(__file__).resolve().parents[2] / 'ta/closedPNL' / 'trades.json')
print(json_file_path)
# Read JSON from files
with open('D:/_/gitRepos/phoenixRisen/ta/closedPNL/trades.json', 'r') as trades_file:
    api_trades_response = json.loads(trades_file.read())

with open('D:/_/gitRepos/phoenixRisen/ta/closedPNL/orders.json', 'r') as orders_file:
    api_orders_response = json.loads(orders_file.read())

# Process orders
symbol = 'OP/USDT:USDT'
sorted_orders = sorted(api_orders_response, key=lambda x: x['timestamp'])

current_open_qty = 0
position_opens = []
position_closes = []
position_count = 0
results = []
position_type = None

print("\nProcessing OP orders:")
for order in sorted_orders:
    qty = float(order['filled'])
    ord_type = order['info'].get('ordType', '')
    side = order['side']
    timestamp = order['timestamp']
    action = ""

    # Determine position type if not set
    if position_type is None and ord_type == '1':
        if side == 'sell':
            position_type = 'Short'
        elif side == 'buy':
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
        if side == 'sell' and ord_type == '1':  # Open Short
            if current_open_qty == 0:
                action = "Created new position"
                position_count += 1
            else:
                action = "Added to existing position"
            position_opens.append(order)
            current_open_qty += qty
            status = "Open"
        elif side == 'buy' and ord_type in ['2', '3']:  # Close Short
            position_closes.append(order)
            current_open_qty -= qty
            if current_open_qty <= 0:
                action = "Closed position"
                status = "Closed"
                
                # Calculate PNL
                total_open_qty = sum(float(o['filled']) for o in position_opens)
                total_close_qty = sum(float(c['filled']) for c in position_closes)
                
                if total_open_qty == total_close_qty and total_open_qty > 0:
                    open_trades = [t for t in api_trades_response if t['symbol'] == symbol and t['side'] == 'sell' and any(abs(t['timestamp'] - o['timestamp']) < 1000 for o in position_opens)]
                    close_trades = [t for t in api_trades_response if t['symbol'] == symbol and t['side'] == 'buy' and any(abs(t['timestamp'] - c['timestamp']) < 1000 for c in position_closes)]
                    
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
        if side == 'buy' and ord_type == '1':  # Open Long
            if current_open_qty == 0:
                action = "Created new position"
                position_count += 1
            else:
                action = "Added to existing position"
            position_opens.append(order)
            current_open_qty += qty
            status = "Open"
        elif side == 'sell' and ord_type in ['2', '3']:  # Close Long
            position_closes.append(order)
            current_open_qty -= qty
            if current_open_qty <= 0:
                action = "Closed position"
                status = "Closed"
                
                # Calculate PNL
                total_open_qty = sum(float(o['filled']) for o in position_opens)
                total_close_qty = sum(float(c['filled']) for c in position_closes)
                
                if total_open_qty == total_close_qty and total_open_qty > 0:
                    open_trades = [t for t in api_trades_response if t['symbol'] == symbol and t['side'] == 'buy' and any(abs(t['timestamp'] - o['timestamp']) < 1000 for o in position_opens)]
                    close_trades = [t for t in api_trades_response if t['symbol'] == symbol and t['side'] == 'sell' and any(abs(t['timestamp'] - c['timestamp']) < 1000 for c in position_closes)]
                    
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
                        gross_pnl = (close_avg - open_avg) * total_open_qty
                        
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

    print(f"Order: {side} {ord_type} Qty: {qty}, Timestamp: {timestamp}")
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