# https://x.com/i/grok?conversation=1898511547602723231
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import time
thisSubAcct = 'sechs'
exchange      = fn_getExchangeForThisSubAcct(thisSubAcct)

tv_ticker = 'arb'
symbol_phemex = fn_phemexSymbolFromTVsymbol(tv_ticker)
symbol = 'ARB/USDT:USDT'
# symbol = symbol_phemex

# Step 1: Fetch all open TP orders and their sizes
open_orders = exchange.fetch_open_orders(symbol)
# print(open_orders)
tp_orders = [o for o in open_orders if o['side'] == 'buy' and o['type'] == 'limit']
# print(tp_orders)
# tp_orders = [o for o in open_orders if o['info'].get('side', '').lower() == 'buy'   and o['info'].get('orderType', '').lower() == 'limit']
# print(tp_orders)

if not tp_orders:
    print("No TP orders found.")
    exit()

# Process each TP order in a loop
for tp_order in tp_orders:
    order_id = tp_order['id']
    amount = tp_order['amount']  # Size from the original order (e.g., 0.01 BTC)
    original_price = tp_order['price']
    print(f"Processing Order: ID={order_id}, Size={amount} BTC, Original Price=${original_price}")

    # Step 2: Fetch best bid and adjust TP with Post-Only
    orderbook = exchange.fetch_order_book(symbol, limit=1)
    best_bid = orderbook['bids'][0][0]
    current_price = exchange.fetch_ticker(symbol)['last']
    new_tp_price = best_bid + 5  # e.g., $59,995 if best bid is $59,990
    if new_tp_price >= current_price:
        new_tp_price = current_price - 1
    print(f"Best Bid: ${best_bid}, New TP: ${new_tp_price}")


