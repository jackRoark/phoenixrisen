import ccxt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
import config
import json
from myFunctions import *
from pprint import pprint
import datetime

exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})

symbol = "ENJ/USD:USD"
orderID = "6a8f1880-058c-4eec-a6c0-d0d5c9fd7a0b" # for canceling
spacetime = datetime.datetime.now().strftime('%y%m%d_%H%M') # for client order id
amount        = 1      # number of contracts
price_trigger = 1.0587  # aka Trigger/Activation Price
price_limit   = 1.0587  # aka Order Price
price_tp    = 0.0705  # for bracket
price_entry = 0.0702  # for bracket
price_sl    = 0.0695  # for bracket
lastOrMark = "ByLastPrice" #  ByLastPrice/ByMarkPrice
long_bracket_limit  = False #   
long_bracket_market = False #   
long_TP             = False #  sell ≥ price_trigger (LP/MP)   }}}          
long_ENTRY_breakout = False #  buy  ≥ price_trigger            }}}  
long_ENTRY_dip      = False #  buy  ≤ price_trigger            }}} 
long_SL             = False #  sell ≤ price_trigger (LP/MP)   }}}          
cancel              = False #
query               = False #

if long_bracket_limit:
    type   = "Limit"
    side   =  "Buy"
    amount = 1
    price  = price_entry # None if market, else price_entry
    params = {
        'stopLossPrice': price_sl,
        'takeProfitPrice': price_tp,
        'clOrdID': "long_bracket_limit" + "__" + spacetime,
        "tpTrigger": "ByLastPrice",
        "slTrigger": "ByMarkPrice"
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif long_bracket_market:
    type   = "Market"
    side   =  "Buy"
    amount = 1
    price  = None # None if market, else price_entry
    params = {
        'stopLossPrice': price_sl,
        'takeProfitPrice': price_tp,
        'clOrdID': "long_bracket_market" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif long_TP:      #trigger UNDER limit
    # sell ≥ price_trigger
    type   = "LimitIfTouched"
    # type   = "Limit"
    side   =  "Sell"
    amount = 1
    price  = price_limit
    params = {
        'stopPrice': price_trigger,
        'clOrdID': "long_TP" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif long_ENTRY_breakout:
    # buy ≥ price_trigger (limit is below trigger for maker)
    type   = "StopLimit"
    # type   = "Limit"
    side   =  "Buy"
    amount = 1
    price  = price_limit
    params = {
        'stopPrice': price_trigger,
        'clOrdID': "long_ENTRY_breakout" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif long_ENTRY_dip:
    # buy <= price_trigger (limit is under trigger)
    type   = "LimitIfTouched"
    side   =  "Buy"
    amount = 1
    price  = price_limit
    params = {
        'stopPrice': price_trigger,
        'clOrdID': "long_ENTRY_dip" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif long_SL:
    # ≤ 2.555 (LP) -- StopLimit
    type   = "StopLimit"
    side   =  "Sell"
    amount = 1
    price  = price_limit
    params = {
        'stopPrice': price_trigger,
        'clOrdID': "long_SL" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif cancel:
    # no params
    thisOrderResponse = exchange.cancelOrder(orderID, symbol)
elif query:
    thisOrderResponse = exchange.fetchOrder(orderID, symbol)
else:
    print("nothing happened")
    quit()



pprint(thisOrderResponse)
fn_jsonResultsToFile(symbol.split("/")[0], thisOrderResponse)
        