#region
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

#endregion
symbol = "DOT/USD:USD"
orderID = "c6e3090f-8e5e-4876-9d1a-08d5d6ca6d3c" # for canceling
spacetime = datetime.datetime.now().strftime('%y%m%d_%H%M') # for client order id
amount        = 1      # number of contracts
price_trigger = 147.78  # aka Trigger/Activation Price
price_limit   = 147.78  # aka Order Price
price_tp    = 221.57  # for bracket
price_entry = 217.73  # for bracket
price_sl    = 213.68  # for bracket
lastOrMark = "ByLastPrice" #  ByLastPrice/ByMarkPrice

price_tp_L = 16.348
price_sl_L = 15.745
lig_L      = 0.7967 #jsut for reference

lig_S      = 1.5912 #jsut for reference
price_sl_S = 1.5400
price_tp_S = 1.5132

long_bracket_limit  = False #   
long_bracket_market = False #   
long_EntrySL_market = False # 
long_TP_lit         = False #  sell ≥ price_trigger (LP/MP)  
long_TP_limit       = False #   
long_EntrySLm_TPl   = False # $$$$$ combined long_EntrySL_market & long_TP_limit
short_EntrySLm_TPl  = False # $$$$$ combined EntrySL_market & TP_limit for shorting
long_ENTRY_breakout = False #  buy  ≥ price_trigger          
long_ENTRY_dip      = False #  buy  ≤ price_trigger          
long_ENTRY_limit    = False #  buy < current
long_SL             = False #  sell ≤ price_trigger (LP/MP)  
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
        # 'takeProfitPrice': price_tp,
        'clOrdID': "long_bracket_market" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif long_EntrySL_market:
    type   = "Market"
    side   =  "Buy"
    amount = 1
    price  = None # None if market, else price_entry
    params = {
        'stopLossPrice': price_sl_L,
        # 'takeProfitPrice': price_tp,
        'clOrdID': "long_EntrySL_market" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif long_TP_lit:
    type   = "LimitIfTouched"
    side   =  "Sell"
    amount = 1
    price  = price_limit
    params = {
        'stopPrice': price_trigger,
        'clOrdID': "long_TP" + "__" + spacetime,
        "triggerType": lastOrMark, 
        # "timeInForce": "PostOnly"
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif long_TP_limit:
    type   = "Limit"
    side   =  "Sell"
    amount = 1
    price  = price_tp_L
    params = {
        'clOrdID': "long_TP" + "__" + spacetime,
        "triggerType": lastOrMark, 
        # "timeInForce": "PostOnly"
        # 'reduceOnly': True
        'closeOnTrigger': True
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif long_EntrySLm_TPl:
    type   = "Market"
    side   =  "Buy"
    amount = 1
    price  = None # None if market, else price_entry
    params = {
        'stopLossPrice': price_sl_L,
        # 'takeProfitPrice': price_tp,
        'clOrdID': "long_EntrySLm" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
    type   = "Limit"
    side   =  "Sell"
    amount = 1
    price  = price_tp_L
    params = {
        'clOrdID': "long_TPl" + "__" + spacetime,
        "triggerType": lastOrMark, 
        # "timeInForce": "PostOnly"
        # 'reduceOnly': True
        'closeOnTrigger': True
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif short_EntrySLm_TPl:
    type   = "Market"
    side   =  "Sell"
    amount = 1
    price  = None # None if market, else price_entry
    params = {
        'stopLossPrice': price_sl_S,
        # 'takeProfitPrice': price_tp,
        'clOrdID': "short_EntrySLm" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    # sleep?
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
    type   = "Limit"
    side   =  "Buy"
    amount = 1
    price  = price_tp_S
    params = {
        'clOrdID': "short_TPl" + "__" + spacetime,
        "triggerType": lastOrMark, 
        # "timeInForce": "PostOnly"
        # 'reduceOnly': True
        'closeOnTrigger': True
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)

elif long_ENTRY_breakout: # buy ≥ price_trigger          
    # buy ≥ price_trigger (limit is below trigger for maker)
    type   = "StopLimit" # "Stop"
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
        "triggerType": lastOrMark, 
        "timeInForce": "PostOnly"
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif long_ENTRY_limit:
    # buy <= price_trigger (limit is under trigger)
    type   = "Limit"
    side   =  "Buy"
    amount = 1
    price  = price_limit
    params = {
        'clOrdID': "long_ENTRY_limit" + "__" + spacetime,
        "triggerType": lastOrMark, 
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
        "triggerType": lastOrMark,
        # 'reduceOnly': True
        'closeOnTrigger': True
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
elif cancel:
    # no params
    # thisOrderResponse = exchange.cancelOrder(orderID, symbol)
    # thisOrderResponse = exchange.cancel_all_untriggered_conditional_orders()
    # thisOrderResponse = exchange.cancelAllOrders(symbol)
    # thisOrderResponse = exchange.cancelUnifiedOrder(symbol=symbol)
    params = {
        'untriggered': True #ccxt's name 'untriggered_order' wasn't working
    }
    # False to cancel non-conditional orders, True to cancel conditional orders
    # True  = cancel Active
    # False = cancel Conditional
    thisOrderResponse = exchange.cancelAllOrders(symbol, params)
    params = {
        'untriggered': False
    }
    thisOrderResponse = exchange.cancelAllOrders(symbol, params)

elif query:
    thisOrderResponse = exchange.fetchOrder(orderID, symbol)
else:
    print("nothing happened")
    quit()



pprint(thisOrderResponse)
fn_jsonResultsToFile(symbol.split("/")[0], thisOrderResponse)
          