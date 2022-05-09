DEP
import ccxt
import config
import json

exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# tradingview says TRADE~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# get balance
#     calc 3% to use for this position
balance  = 
percent3 = 

# passed in from tv
print(thisLast)
atr = 0.0030
fudgeFactor = 0.999 #go just before the atr*4
pricePrecision_phemex = 1ts

# use ticker to get last traded price
thisSymbol = "ADA/USD:USD"
thisLast = exchange.fetchTicker(thisSymbol).get("last")
thisClose = exchange.fetchTicker(thisSymbol).get("close")
thisContractSize = 
leverage = 
liq = 
this




# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# tradingview says LONG~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ENTRY -- (StopLimit) buy limit price = last * 1.005
price_stopLimit_buy = thisLast * 1.005
print(price_stopLimit_buy)

# TP -- (LimitIfTouched) close + atr*4
price_TP_sell = thisClose + ((atr * 4) * fudgeFactor) 
print(price_TP_sell)

# SL -- 
price_SL_sell = thisClose - ((atr * 4) * fudgeFactor) 
print(price_SL_sell)

print(round(price_stopLimit_buy, pricePrecision_phemex))
print(round(price_TP_sell, pricePrecision_phemex))
print(round(price_SL_sell, pricePrecision_phemex))




# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# # tradingview says SHORT~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# buy limit price = close * 0.995%




