from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc

tv_ticker = 'tia'

symbol_phemex = fn_phemexSymbolFromTVsymbol(tv_ticker)

orderbook = exchange.fetch_order_book(symbol_phemex, limit=1)
best_bid = orderbook['bids'][0][0]
current_price = exchange.fetch_ticker(symbol_phemex)['last']

print(
    f'\norderbook::{orderbook}'
    f'\nbest_bid::{best_bid}'
    f'\ncurrent_price::{current_price}')