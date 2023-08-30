# DEP wasn't being used but now it's totally obsolete because of fn_getExchangeForThisSubAcct

# a oneliner to import when ccxt is needed
# import like this: 
#     from gcf_mothersDay import ccxt_kit

import sys
# the directory to import from (same dir)-->but why?
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/')
from gcf_mothersDay import config  
import ccxt

global exchange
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
# print('hollow')