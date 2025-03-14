from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import time

tv_ticker = 'flm'

symbol_phemex = fn_phemexSymbolFromTVsymbol(tv_ticker)

orderbook = exchange.fetch_order_book(symbol_phemex, limit=1)
best_bid = orderbook['bids'][0][0]
best_biP = orderbook['bids'][0][1]
current_price = exchange.fetch_ticker(symbol_phemex)['last']

print(
    # f'\norderbook::{orderbook}'
    f'\nbest_bid::{best_bid}'
    f'\nbest_biP::{best_biP}'
    f'\ncurrent_price::{current_price}'
    f'\ncurrent_price_01p::{current_price*1.0001}'
    )

'''
https://x.com/i/grok?conversation=1898511547602723231
questions:
if I do the limit, without the postOnly, and it hits like a maker, will I at least
    get the price or better I defined?
    if I "Option 1: Limit Order Without "Post-Only" (Likely Taker)", will I get the price I set?
Xwhy last instead of mark
Xand of course has to be below the best ask
Xafter looking at this, it's not really necessary to care about the current price, just the best bid, no?

remember, my original question was that I already had a limit tp set up, and I wanted to bring it down. so far all your examples have been to create new orders. 

1.) what would happen to the original limit order I already had set up?
2.) isn't it better to edit the original limit order? If so, how?

what about the limit tp I had there from before?

# still a maker-----------------------------
tp       - old
current  
tp       - new, postOnly
best bid is briefly below 


# WON'T be a maker-----------------------------rejected 
# 62,000 tp-old
# 60,010 best ask---someone else selling at this
# 60,000 current  
# 59,990 best bid---buyer ready buy at this price
# 59,950 tp-new
# 58,000 entry


# WILL be a maker-----------------------------
# 62,000 tp-old
# 60,010 best ask---someone else selling at this
# 60,000 current  
# 59,995 tp-new
# 59,990 best bid---buyer ready buy at this price
# 58,000 entry

	1. Fetch the Original Order: Get its ID and confirm it’s active.
	2. Edit the Price: Adjust the TP to $59,995 with "Post-Only", retrying if rejected.
	3. Fallback: If "Post-Only" keeps failing, remove it to execute as a taker.

can we grab the position size when we get the id? since we're going to be doing this in a loop for dozens of orders at a time, it would be best to let it tell us the size, instead of us having to provide it again, right?

'''