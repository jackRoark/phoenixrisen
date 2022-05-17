#region import,exchange
import ccxt
import config
import datetime

exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})
#endregion

symbol = "NEAR/USD:USD"
spacetime = datetime.datetime.now().strftime('%y%m%d_%H%M') # for client order id
amount        = 1      # number of contracts
lastOrMark = "ByLastPrice" #  ByLastPrice/ByMarkPrice

price_tp_L = 7
price_sl_L = 6
lig_L      = 0.7967 #jsut for reference

lig_S      = 1.5912 #jsut for reference
price_sl_S = 1
price_tp_S = 1

long_EntrySLm_TPl   = True # $$$$$ combined long_EntrySL_market & long_TP_limit
short_EntrySLm_TPl  = False # $$$$$ combined EntrySL_market & TP_limit for shorting
 
if long_EntrySLm_TPl:
    type   = "Market"
    side   =  "Buy"
    amount = 1
    price  = None # None if market, else price_entry
    params = {
        'stopLossPrice': price_sl_L,
        'clOrdID': "long_EntrySLm" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
    thisMarketID_for_scnd_orderDetails_e = thisOrderResponse.get(id)

    type   = "Limit"
    side   =  "Sell"
    amount = 1
    price  = price_tp_L
    params = {
        'clOrdID': "long_TPl" + "__" + spacetime,
        "triggerType": lastOrMark, 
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
        'clOrdID': "short_EntrySLm" + "__" + spacetime,
        "triggerType": lastOrMark
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)

    type   = "Limit"
    side   =  "Buy"
    amount = 1
    price  = price_tp_S
    params = {
        'clOrdID': "short_TPl" + "__" + spacetime,
        "triggerType": lastOrMark, 
        'closeOnTrigger': True
    }
    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
else:
    print("nothing happened")
    quit()



print(thisMarketID_for_scnd_orderDetails_e)
