from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime

# Set up exchange
thisSubAcct = 'five'
coin        = 'jUp' 
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

# Define time range
start_date = datetime(2025, 2, 25, 0, 0, 0, 0)
end_date = datetime(2025, 2, 28, 23, 59, 59)
start_timestamp = int(start_date.timestamp() * 1000)
end_timestamp = int(end_date.timestamp() * 1000)

params_fetchMyTrades = {
                              'symbol': symbol_phemex, # comment out for all (1of2) #||||||||||||||||||||||||||||||||
                              'currency': 'USDT', 
                              'ordType'  : '', # see below for number
                              'start': start_timestamp, 
                            #   'end'  : fn_epochIso('2024-03-25 12:59:59'), 
                              'offset': 0, 'limit': 200, 'withCount':''
                              } # currency*, start*, end*, offset*, limit*
all_trades = exchange.fetch_my_trades(params=params_fetchMyTrades)

params_fetchedClosedOrders = {'currency': 'USDT',
                              'ordStatus': '7',
                              'ordType': '',
                              'start': start_timestamp,
                              'offset': 0,
                              'limit': 200}
all_orders = exchange.fetchClosedOrders(
                                        symbol_phemex,  # comment out for all 2of2 #||||||||||||||||||||||||||||||||
                                        params=params_fetchedClosedOrders)


print("Total trades fetched:", len(all_trades))
print("Total closed orders fetched:", len(all_orders))

# Extract unique symbols from orders
symbols = list(set(order['symbol'] for order in all_orders))
position_data = {symbol: {'current_open_qty': 0, 'position_opens': [], 'position_closes': [], 'position_type': None} for symbol in symbols}
results = []
position_count = 0

def find_trades_for_orders(symbol, order_list, side, used_trades):
    matched_trades = []
    for order in order_list:
        order_qty = float(order['info']['orderQtyRq'])
        accumulated_qty = 0
        for trade in all_trades:
            if (trade['symbol'] == symbol and
                trade['side'] == side and
                float(trade['info']['orderQtyRq']) == order_qty and
                # trade not in used_trades):
                trade['id'] not in used_trades):  # Use trade['id'] instead of trade
                matched_trades.append(trade)
                accumulated_qty += trade['amount']
                # used_trades.add(trade)  # Mark as used
                used_trades.add(trade['id'])  # Add trade ID to set
                print(f"Matched trade {trade['id']} for order {order['id']}, qty: {trade['amount']}, price: {trade['price']}")
                if accumulated_qty >= order['filled']:
                    break
    return matched_trades

print("\nProcessing orders for all symbols:")
for symbol in symbols:
    used_trades = set()  # Initialize here, once per script run, before processing orders
    print(f"\n--- Processing {symbol} ---")
    symbol_orders = [order for order in all_orders if order['symbol'] == symbol]
    sorted_orders = sorted(symbol_orders, key=lambda x: x['timestamp'])
    pos = position_data[symbol]
    
    for order in sorted_orders:
        qty = float(order['filled'])
        action = ""
        status = "Open"
        
        if pos['position_type'] is None and order['info'].get('ordType') == '1':
            pos['position_type'] = 'Long' if order['side'] == 'buy' else 'Short'
        
        if pos['position_type'] == 'Long':
            if order['side'] == 'buy' and order['info'].get('ordType') == '1':
                if pos['current_open_qty'] == 0:
                    action = f"Created new long position for {symbol}"
                    position_count += 1
                else:
                    action = f"Added to existing long position for {symbol}"
                pos['position_opens'].append(order)
                pos['current_open_qty'] += qty
            elif order['side'] == 'sell' and order['info'].get('ordType') in ['2', '3']:
                pos['position_closes'].append(order)
                pos['current_open_qty'] -= qty
                if pos['current_open_qty'] <= 0:
                    action = f"Closed long position for {symbol}"
                    status = "Closed"
                    total_open_qty = sum(float(o['filled']) for o in pos['position_opens'])
                    total_close_qty = sum(float(c['filled']) for c in pos['position_closes'])
                    if total_open_qty == total_close_qty and total_open_qty > 0:
                        open_trades = find_trades_for_orders(symbol, pos['position_opens'], 'buy', used_trades)
                        close_trades = find_trades_for_orders(symbol, pos['position_closes'], 'sell', used_trades)
                        print(f"{symbol} closing: {len(open_trades)} open trades, {len(close_trades)} close trades")
                        if open_trades and close_trades:
                            open_avg = sum(t['price'] * t['amount'] for t in open_trades) / total_open_qty
                            close_avg = sum(t['price'] * t['amount'] for t in close_trades) / total_close_qty
                            total_fee = sum(float(t['fee']['cost']) for t in open_trades + close_trades)
                            gross_pnl = (close_avg - open_avg) * total_open_qty
                            pnl = gross_pnl - total_fee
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
        
        elif pos['position_type'] == 'Short':
            if order['side'] == 'sell' and order['info'].get('ordType') == '1':
                if pos['current_open_qty'] == 0:
                    action = f"Created new short position for {symbol}"
                    position_count += 1
                else:
                    action = f"Added to existing short position for {symbol}"
                pos['position_opens'].append(order)
                pos['current_open_qty'] += qty
            elif order['side'] == 'buy' and order['info'].get('ordType') in ['2', '3']:
                pos['position_closes'].append(order)
                pos['current_open_qty'] -= qty
                if pos['current_open_qty'] <= 0:
                    action = f"Closed short position for {symbol}"
                    status = "Closed"
                    total_open_qty = sum(float(o['filled']) for o in pos['position_opens'])
                    total_close_qty = sum(float(c['filled']) for c in pos['position_closes'])
                    if total_open_qty == total_close_qty and total_open_qty > 0:
                        open_trades = find_trades_for_orders(symbol, pos['position_opens'], 'sell', used_trades)
                        close_trades = find_trades_for_orders(symbol, pos['position_closes'], 'buy', used_trades)
                        print(f"{symbol} closing: {len(open_trades)} open trades, {len(close_trades)} close trades")
                        if open_trades and close_trades:
                            open_avg = sum(t['price'] * t['amount'] for t in open_trades) / total_open_qty
                            close_avg = sum(t['price'] * t['amount'] for t in close_trades) / total_close_qty
                            total_fee = sum(float(t['fee']['cost']) for t in open_trades + close_trades)
                            gross_pnl = (open_avg - close_avg) * total_open_qty
                            pnl = gross_pnl - total_fee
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
        
        print(f"Order: {order['side']} {order['info'].get('ordType')} Qty: {qty}, Timestamp: {order['timestamp']}")
        print(f"  Size: {pos['current_open_qty']:.2f}")
        print(f"  Status: {status}")
        print(f"  Action: {action}")
        print(f"  Position Type: {pos['position_type'] or 'Not Set'}")
        print(f"  Position Count: {position_count}")
        print("---")

print("\nTrades Results:")
for result in results:
    print(f"{result['symbol']} ({result['position_type']}), Open: {result['open_time']}, Close: {result['close_time']}, "
          f"Size: {result['order_size']}, Realized PNL: {result['pnl']:.4f} USDT")