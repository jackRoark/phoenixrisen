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


price_tp_L = "2.579"
int__price_tp_L       = float(price_tp_L)
print(int__price_tp_L)
this_stopPxEp         = exchange.to_ep(int__price_tp_L, market)    
print(this_stopPxEp)

print('ffffffffffffffffffffffffffffff')

bandUpper = "21700"
close     = "22150"
bandLower = "22450"
price_tp_L = bandUpper


atr_reverseEngineered = (float(price_tp_L) - float(close))/4
float__price_start    = (float(price_tp_L) + atr_reverseEngineered)
this_stopPxEp         = exchange.to_ep(float__price_start, market)         # activation AND stop (until it goes above the pegOffsetValueEp)
this_pegOffsetValueEp = exchange.to_ep(atr_reverseEngineered, market) 

print(f'close                 :::{close    }'       )
print(f'price_tp_L            :::{price_tp_L    }'       )
print(f'atr_reverseEngineered :::{atr_reverseEngineered    }'       )
print(f'float__price_start    :::{float__price_start    }'       )
print(f'this_stopPxEp         :::{this_stopPxEp        }'       )
print(f'this_pegOffsetValueEp :::{this_pegOffsetValueEp}'       )
