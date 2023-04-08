# get/set leverage/risklimit, but was also using just to show all the leverages
# not used in live
# ccxt has no set_risklimit
# from leverage.py, leveragesGet.py
import requests
import json
from gcf_mothersDay import config  
import ccxt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import *
exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap',
        'enableRateLimit': True,
        'verbose': True
    }
})
markets = exchange.load_markets()
# leverage, always set to cross max first```````````````````````````````````````````````````````````````````````````
symbol = 'AXSUSDT'
tv_ticker = 'AXSUSDT.P'
symbol = fn_phemexSymbolFromTVsymbol(tv_ticker)

setThisLev = 7 # whatever. it will be overwritten with the next line
# params = {"leverage": 0} # 0 = cross @ max\=
# params = {"marginMode": 'cross'} # 0 = cross @ max\=
# thisLeverageResponse = exchange.setLeverage(setThisLev, symbol, params)
# print(thisLeverageResponse)
# quit()

# marginMode = 'cross'
# symbol = 'SUSHI/USDT:USDT'
# params = {"marginMode": 'isolated'} # 0 = cross @ max\=
# this_setMarginModeResponse = exchange.setMarginMode(marginMode=marginMode, symbol=symbol, params=params)
# print(this_setMarginModeResponse)

print(f'symbol:::{symbol} ')
this_setPositionModeResponse = exchange.set_position_mode(hedged=False, symbol=symbol)
print('this_setPositionModeResponse:::', this_setPositionModeResponse)

# params = {leverageRr=7, longLeverageRr=4, shortLeverageRr=2}
params = {}
this_set_leverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol, params=params)
print('this_set_leverageResponse:::', this_set_leverageResponse)


# no such thing:
# this_fetch_position_mode = exchange.fetch_position_mode()
# print('this_fetch_position_mode:::', this_fetch_position_mode)