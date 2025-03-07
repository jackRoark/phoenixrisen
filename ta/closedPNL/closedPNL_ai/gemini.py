from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
from datetime import datetime

# Configuration for exchange connection
thisSubAcct = 'five'
coin = 'CAKE'
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

# Define time range for fetching trades and orders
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
# --^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^leave me shit alone!
# Initialize position tracking
position_data = {}
used_trades = set()
results = []
position_count = 0

def find_trades_for_orders(order, trades, used_trades):
    matched_trades = []
    for trade in trades:
        if trade['info']['orderId'] == order['info']['orderId'] and trade['id'] not in used_trades:
            matched_trades.append(trade)
    return matched_trades

# Process orders
for order in all_orders:
    if order['symbol'] == symbol_phemex:
        symbol = order['symbol']
        qty = order['amount']
        price = order['price']
        side = order['side']
        timestamp = order['timestamp']
        order_id = order['info']['orderId']

        if symbol not in position_data:
            position_data[symbol] = {
                'position_opens': [],
                'position_closes': [],
                'current_open_qty': 0,
                'position_type': None
            }
        pos = position_data[symbol]
        status = "Open"
        action = "No Action"

        print(f"\nOrder: {side} {order['info'].get('ordType')} Qty: {qty}, Timestamp: {timestamp}")
        print(f"  Order ID: {order_id}")
        print(f"  Current Size: {pos['current_open_qty']:.2f}")
        print(f"  Position Type: {pos['position_type'] or 'Not Set'}")
        print(f"  Position Count: {position_count}")
        print(f"  Used Trades: {used_trades}")
        print(f"  position_data: {position_data}")

        if side == 'buy':
            if pos['current_open_qty'] == 0:
                pos['position_type'] = 'Long'
                action = f"Created new long position for {symbol}"
                position_count += 1
            pos['current_open_qty'] += qty
            pos['position_opens'].append(order)
        elif side == 'sell':
            if pos['current_open_qty'] == 0:
                pos['position_type'] = 'Short'
                action = f"Created new short position for {symbol}"
                position_count += 1
            pos['current_open_qty'] -= qty
            pos['position_closes'].append(order)

        matched_trades = find_trades_for_orders(order, all_trades, used_trades)

        for trade in matched_trades:
            print(f"Matched trade {trade['id']} for {symbol}, qty: {trade['amount']}, price: {trade['price']}")
            used_trades.add(trade['id'])

            if pos['position_type'] == 'Long' and side == 'sell':
                pnl = (trade['price'] - pos['position_opens'][0]['price']) * trade['amount']
                fee = trade['fee']['cost']
                print(f"  PNL Total so far: {pnl:.4f} USDT")
                print(f"  Delta (sell - buy): {trade['price'] - pos['position_opens'][0]['price']}")

            elif pos['position_type'] == 'Short' and side == 'buy':
                pnl = (pos['position_opens'][0]['price'] - trade['price']) * trade['amount']
                fee = trade['fee']['cost']
                print(f"  PNL Total so far: {pnl:.4f} USDT")
                print(f"  Delta (buy - sell): {pos['position_opens'][0]['price'] - trade['price']}")

        if abs(pos['current_open_qty']) < 0.0001 and pos['position_type'] is not None:
            status = "Closed"
            action = f"Closed {pos['position_type']} position for {symbol}"
            pnl_total = 0
            for open_order in pos['position_opens']:
                for close_order in pos['position_closes']:
                    trades_for_open = find_trades_for_orders(open_order, all_trades, set())
                    trades_for_close = find_trades_for_orders(close_order, all_trades, set())

                    for open_trade in trades_for_open:
                        for close_trade in trades_for_close:
                            if open_trade['id'] == close_trade['id']:
                                if pos['position_type'] == 'Long':
                                    pnl = (close_trade['price'] - open_trade['price']) * close_trade['amount']
                                elif pos['position_type'] == 'Short':
                                    pnl = (open_trade['price'] - close_trade['price']) * close_trade['amount']
                                pnl_total += pnl

            results.append({
                'symbol': symbol,
                'order_size': abs(pos['current_open_qty']),
                'pnl': pnl_total,
                'position_type': pos['position_type'],
                'open_time': min(o['timestamp'] for o in pos['position_opens']),
                'close_time': max(c['timestamp'] for c in pos['position_closes'])
            })
            pos['position_opens'] = []
            pos['position_closes'] = []
            pos['current_open_qty'] = 0
            pos['position_type'] = None
            used_trades.clear()
        else:
            action = f"Partially closed {pos['position_type']} position for {symbol}"

        print(f"  Size: {pos['current_open_qty']:.2f}")
        print(f"  Status: {status}")
        print(f"  Action: {action}")
        print("---")

print("\nTrades Results:")
counter = 1
for result in results:
    print(f"{counter}.) {result['symbol']} ({result['position_type']}), Open: {result['open_time']}, Close: {result['close_time']}, "
          f"Size: {result['order_size']}, Realized PNL: {result['pnl']:.4f} USDT")
    counter += 1