
from datetime import datetime as dt, timezone
from time import sleep
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
from fns_misc import *
import config_ta
import json

import ccxt
exchange = ccxt.phemex({
    # 'apiKey': config.API_KEY__PHEMEX,
    # 'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap',
        'enableRateLimit': True, #default
        'verbose': True
    }
})

# list_liveSymbols_0 = fn_liveSymbols()
list_liveSymbols_0 = [
    'BTCUSD', 'BTCUSDT',
    'ADAUSD', 'ADAUSDT',
    'DOGEUSD', 'DOGEUSDT'
        ]

counter = 2
for coin in list_liveSymbols_0:

    thisSymbol = fn_phemexSymbolFromTVsymbol(coin)

    symbol    = thisSymbol
    params = {}
    jsonText_fetchTicker = exchange.fetchTicker(symbol, params)
    
    strDumped = json.dumps(jsonText_fetchTicker, indent=4)
    print(strDumped)
    symbol          = jsonText_fetchTicker['symbol']
    volume          = jsonText_fetchTicker['baseVolume']
    turnover        = jsonText_fetchTicker['quoteVolume']
    info_symbol     = jsonText_fetchTicker['info'].get("symbol")
    info_turnoverEv = jsonText_fetchTicker['info'].get("turnoverEv")
    info_turnoverRv = jsonText_fetchTicker['info'].get("turnoverRv")
    info_volume     = jsonText_fetchTicker['info'].get("volume")
    info_volumeRq   = jsonText_fetchTicker['info'].get("volumeRq")
    
    if info_volume is not None:
        final_volume = f'{float(info_volume):,.0f} (no suffix ? WRONG!)'
    elif info_volumeRq is not None:
        final_volume = f'{float(info_volumeRq):,.0f} (was Rq)'
    else:
        final_volume = 'ERROR 74'

    if info_turnoverEv is not None:
        final_turnover = f"{int(info_turnoverEv)/10000:,.0f} (was Ev so /10,000)"
    elif info_turnoverRv is not None:
        final_turnover = f'{float(info_turnoverRv):,.0f} (was Rv)'
    else:
        final_turnover = 'ERROR 75'
        

    # info_volumeEv   = jsonText_fetchTicker['info'].get("volumeEv")

    print(f'symbol  :::{info_symbol    } \n' +
          f'turnover:::${final_turnover} \n' +
          f'volume  :::{final_volume   } coins (not dollars)'
        )


    print(f"will now wait 7s before doing {counter}/{len(list_liveSymbols_0)}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    sleep(1)
    
    counter += 1
