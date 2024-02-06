from fns_ccxt import *

tuples_tpSlSubaccts = [
    (10, 1.5, 'eins' ),
    (10, 2  , 'zwei' ),
    (10, 3  , 'drei' ),
    (5 , 1.5, 'fier' ),
    (5 , 2  , 'five' ),
    (5 , 3  , 'sechs')
    ]

# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ PLACE ORDER LOOP $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
for tup in tuples_tpSlSubaccts:
    thisSubAcct = tup[2]

    params  = {"symbol":"FXSUSDT.P"}

    # ********************************************************
    exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
    # ********************************************************    

    # response = exchange.cancelAllOrders("FXSUSDT")--
    above half worked?... --it's supposed to be positions, like in the web interface ("Confirm to close all positions at market price and cancel all related orders?")
    or  cancel active order and cancel conditional order https://github.com/phemex/phemex-api-docs/blob/master/Public-Contract-API-en.md#cancelorder

    ...below doesn't 
    response = exchange.closePosition("FXSUSDT")

    print(f'thisSubAcct:::{thisSubAcct}, response:::{response}')

    ABORT...too complicated and not worth the time if it's just while testing new strat