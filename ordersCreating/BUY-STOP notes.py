tv_bandUpper =       jsonFromTV.get("bandUpper")
tv_buyStop   = float(jsonFromTV.get("buyStop"))      
tv_close     = float(jsonFromTV.get("close"))      
tv_bandLower =       jsonFromTV.get("bandLower") 

#-----------------------------------------------
type   = "StopLimit" # "Stop"
side   =  "Buy"
amount = amountContracts
price  = price_limit #None # None if market, else price_entry
params = {
    # 'stopLossPrice': price_sl_L,
    'stopPrice': price_trigger,
    'clOrdID': "an entry and an sl - long", 
    "triggerType": lastOrMark
}
------> Conditional Order
        Long 
        ≥ 6.222 (LP)
        StopLimit
#-----------------------------------------------
# BUY-STOP, LIMIT
type   = "StopLimit" # "Stop"
side   =  "Buy"
amount = amountContracts
price  = price_limit #None # None if market, else price_entry
params = {
    'stopLossPrice': price_sl_L,<---ignored
    'stopPrice': price_trigger,
    'clOrdID': "an entry and an sl - long", 
    "triggerType": lastOrMark
}
------> Conditional Order
        Long           Direction
        6.333          Price
        ≥ 6.222 (LP)   Trigger
        StopLimit      Type

#-----------------------------------------------
# BUY-STOP, MARKET
type   = "Stop" # "Stop"
side   =  "Buy"
amount = amountContracts
price  = None # None if market, else price_entry
params = {
    'stopPrice'    : price_trigger,
    'stopLossPrice': price_sl_L,<---ignored
    'clOrdID': "an entry and an sl - long", 
    "triggerType": lastOrMark
}        
------> Conditional Order
        Long            Direction
        Market Order    Price
        ≥ 6.222 (LP)    Trigger
        Stop            Type