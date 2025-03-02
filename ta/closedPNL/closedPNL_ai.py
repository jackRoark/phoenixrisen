from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime

# Set up exchange
thisSubAcct = 'five'
coin        = 'ZEC' 
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

# Define time range
start_date = datetime(2025, 2, 25, 0, 0, 0, 0)
end_date = datetime(2025, 2, 28, 23, 59, 59)
start_timestamp = int(start_date.timestamp() * 1000)
end_timestamp = int(end_date.timestamp() * 1000)

params_fetchMyTrades = {
                            #   'symbol': symbol_phemex, # comment out for all (1of2) #||||||||||||||||||||||||||||||||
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
                            # symbol_phemex,  # comment out for all 2of2 #||||||||||||||||||||||||||||||||
                            params=params_fetchedClosedOrders)
# api call ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
symbols = list(set(order['symbol'] for order in all_orders))
position_data = {symbol: {'current_open_qty': 0, 'position_opens': [], 'position_closes': [], 'position_type': None} for symbol in symbols}
results = []
position_count = 0

def find_trades_for_orders(symbol, order_list, side, used_trades):
    matched_trades = []
    total_order_qty = sum(float(order['filled']) for order in order_list)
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
    used_trades = set()
    print(f"\n--- Processing {symbol} ---")
    symbol_orders = [order for order in all_orders if order['symbol'] == symbol]
    sorted_orders = sorted(symbol_orders, key=lambda x: x['timestamp'])
    pos = position_data[symbol]
    
    for order in sorted_orders:
        qty = float(order['filled'])
        action = ""
        status = "Open"
        
        if pos['position_type'] is None and order['info'].get('ordType') in ['1', '3']:
            pos['position_type'] = 'Long' if order['side'] == 'buy' else 'Short'
            action = f"Created new {'long' if pos['position_type'] == 'Long' else 'short'} position for {symbol}"
            position_count += 1
            pos['position_opens'].append(order)
            pos['current_open_qty'] += qty if pos['position_type'] == 'Long' else -qty
        
        elif pos['position_type'] == 'Long':
            if order['side'] == 'buy' and order['info'].get('ordType') in ['1', '3']:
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
            if order['side'] == 'sell' and order['info'].get('ordType') in ['1', '3']:
                action = f"Added to existing short position for {symbol}"
                pos['position_opens'].append(order)
                pos['current_open_qty'] -= qty
            elif order['side'] == 'buy' and order['info'].get('ordType') in ['2', '3']:
                pos['position_closes'].append(order)
                pos['current_open_qty'] += qty
                if pos['current_open_qty'] >= 0:
                    action = f"Closed short position for {symbol}"
                    status = "Closed"
                    total_open_qty = sum(float(o['filled']) for o in pos['position_opens'])
                    total_close_qty = sum(float(c['filled']) for c in pos['position_closes'])
                    open_trades = find_trades_for_orders(symbol, pos['position_opens'], 'sell', used_trades)
                    close_trades = find_trades_for_orders(symbol, pos['position_closes'], 'buy', used_trades)
                    print(f"{symbol} closing: {len(open_trades)} open trades, {len(close_trades)} close trades")
                    if open_trades and close_trades:
                        open_avg = sum(t['price'] * t['amount'] for t in open_trades) / sum(t['amount'] for t in open_trades)
                        close_avg = sum(t['price'] * t['amount'] for t in close_trades) / sum(t['amount'] for t in close_trades)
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
        
        # Calculate and print PNL and delta for current state
        if pos['position_type'] == 'Short':
            open_trades_so_far = find_trades_for_orders(symbol, pos['position_opens'], 'sell', set())
            close_trades_so_far = find_trades_for_orders(symbol, pos['position_closes'], 'buy', set())
            if open_trades_so_far and close_trades_so_far:
                open_avg = sum(t['price'] * t['amount'] for t in open_trades_so_far) / sum(t['amount'] for t in open_trades_so_far)
                close_avg = sum(t['price'] * t['amount'] for t in close_trades_so_far) / sum(t['amount'] for t in close_trades_so_far)
                closed_qty = min(sum(t['amount'] for t in open_trades_so_far), sum(t['amount'] for t in close_trades_so_far))
                total_fee_so_far = sum(float(t['fee']['cost']) for t in open_trades_so_far + close_trades_so_far if t['amount'] <= closed_qty)
                delta = open_avg - close_avg
                gross_pnl = delta * closed_qty
                pnl_total = gross_pnl - total_fee_so_far
                print(f"  PNL Total so far: {pnl_total:.4f} USDT")
                print(f"  Delta (sell - buy): {delta:.4f}")
            else:
                print("  PNL Total so far: 0.0000 USDT (no trades matched yet)")
                print("  Delta (sell - buy): 0.0000")

        if pos['current_open_qty'] == 0 and pos['position_type'] is not None:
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