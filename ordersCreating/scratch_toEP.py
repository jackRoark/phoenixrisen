import ccxt
import config
import json

import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import *

exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})


exchange.load_markets()
tv_ticker = 'KNCUSDPERP'
symbol   = fn_phemexSymbolFromTVsymbol(tv_ticker)
market = exchange.market(symbol)
type = 'stop'
side = 'buy'
# stop_price = YOUR_STOP_PRICE_HERE  # ←-----------
# stop_params = {
#     'stopPxEp': exchange.to_ep(stop_price, market),
#     'pegOffsetValueEp': exchange.to_ep(0.1, market),
#     'pegPriceType': 'TrailingStopPeg'
# }
# exchange.verbose = True
# order = exchange.create_order(symbol, type, side, contracts, None, stop_params) # open initial position with the 1.1 % stop los



price_tp_L = "1.369"
int__price_tp_L       = float(price_tp_L)
print(int__price_tp_L)
this_stopPxEp         = exchange.to_ep(int__price_tp_L, market)    
print(this_stopPxEp)

print('ffffffffffffffffffffffffffffff')


float__price_tp_L     = float(price_tp_L)
this_stopPxEp         = exchange.to_ep(float__price_tp_L, market)         # activation AND stop (until it goes above the pegOffsetValueEp)
this_pegOffsetValueEp = exchange.to_ep(-0.05 * float__price_tp_L, market) # xx atr below
# this_stopPxEp         = int__price_tp_L         # activation AND stop (until it goes above the pegOffsetValueEp)
# this_pegOffsetValueEp = -0.05 * int__price_tp_L # xx atr below

print(f'float__price_tp_L    :::{float__price_tp_L    }'       )
print(f'this_stopPxEp        :::{this_stopPxEp        }'       )
print(f'this_pegOffsetValueEp:::{this_pegOffsetValueEp}'       )