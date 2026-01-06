# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# main.py in gcf--pSAR
# from ordersCreating\manual\limitTP_buyORsell.py
#      ordersCreating\gcf_placeOrderLoop\main.py
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc

def fn_pSAR_openClose(request):
    jsonFromTV = request.get_json()   
    tv_orderAction  = jsonFromTV.get("order_action")
    tv_side         = jsonFromTV.get("side")  
    tv_close        = jsonFromTV.get("price_close", 0.0)
    tv_ticker       = jsonFromTV.get("ticker")  
    tv_timeBarClose = jsonFromTV.get("timeClose")  
    print('this print is INSIDE of fn_pSAR_openClose(request)')
    
    someSTring = (f"fn_pSAR_openClose(request) just runded\n" +
                  f"tv_orderAction::{tv_orderAction }\n" +
                  f"tv_side       ::{tv_side        }\n" +
                  f"tv_close      ::{tv_close       }\n" +
                  f"tv_ticker     ::{tv_ticker      }\n" +
                  f"tv_timeBarClose::{tv_timeBarClose}\n" 
                 )

    # some manual vars
    thisSubAcct         = 'gift' 
    symbol_phemex       = fn_phemexSymbolFromTVsymbol(tv_ticker)
    percentOfAccount    = 0.03 # of the amount hardcoded in fns_ccxt
    deltaPNL            = 5.26   
    int_amountContracts = fn_contractQty(symbol_phemex, tv_close, percentOfAccount, thisSubAcct)
    #region: exchange, tp/sl
    exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
    # tp/sl just ballpark, to have something to manipulate
    sign     = 1 if tv_side == 'long' else -1
    price_tp = tv_close * (1 + sign * (deltaPNL / 100)) # increase if long
    price_sl = tv_close * (1 - sign * (deltaPNL / 100))
    #endregion
    someSTring += (f"thisSubAcct::::{thisSubAcct}\n" +
                   f"deltaPNL:::::::{deltaPNL}\n" +
                   f"symbol_phemex::{symbol_phemex}\n" +
                   f"price_tp:::::::{price_tp}\n" +
                   f"price_sl:::::::{price_sl}\n" +
                   f"int_amountContracts:::::::{int_amountContracts}\n"
                   )
    #region: hedge & lev
    # 1.) oneway/hedged-------------------------------------------------------------
    this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
    # 2.) leverage (cross and max leverage)-----------------------------------------
    params = {'hedged': True}
    setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
    this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
    someSTring += f'setThisLev:::::{str(setThisLev)}'
    #endregion

    # close/open; short/long ===================================================
    if tv_orderAction == "order_open":
        if tv_side == 'long':
            _side_market = "Buy"
            _posSide     = 'Long'
            _side_limit  = "Sell"
        elif tv_side == 'short':
            _side_market = "Sell"
            _posSide     = 'Short'
            _side_limit  = "Buy"
        else:
            someSTring += (f"error in tv_side::::{tv_side}\n") 
    elif tv_orderAction == "order_close":
        if tv_side == 'long':
            _side_market = "Sell" # opposite to close
            _posSide     = 'Long'# not opposite to close
        elif tv_side == 'short':
            _side_market = "Buy" # opposite to close
            _posSide     = 'Short'# not opposite to close
        else:
            someSTring += (f"error in tv_side::::{tv_side}\n") 
    else:
        someSTring += (f"error in tv_orderAction::::{tv_orderAction}\n") 

    # entry, sl========================================================entry, sl
    if tv_orderAction == 'order_open':
        type   = "Market"
        side   = _side_market
        amount = int_amountContracts
        price  = None
        params = {
            'posSide': _posSide,
            'stopLoss': {'triggerPrice': price_sl},
            'clOrdID': 'M' + _side_market[:1] + 'e' + symbol_phemex, # [M]arket [B]uy [e]ntry
        }
        b_entrySuccessful = False
        try:
            r_cO_market = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
            someSTring += f'''
                clOrdID_entry:::::::{r_cO_market['info']['clOrdID']}
                '''
            ordStatus  = r_cO_market['info']['ordStatus']
            if ordStatus != 'Suspended':
                b_entrySuccessful = True
        except Exception as e:
            thisErrorMessage = str(e)
            someSTring += f'r_cO_market_ERROR::{thisErrorMessage}\n'
    # tp======================================================================tp
        type   = "Limit"
        side   = _side_limit
        amount = int_amountContracts
        price  = price_tp
        params = {
            'posSide': _posSide,
            'clOrdID': 'L' + side[:1] + 'tp' + symbol_phemex, # [L]imit [B]uy 
            "triggerType": "ByLastPrice", 
            'closeOnTrigger': True
        }
        if b_entrySuccessful == True:
            try:
                r_cO_limitTP = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                someSTring += f'''
                    r_cO_limitTP::::OK
                    '''
            except Exception as e:
                thisErrorMessage = str(e)
                someSTring += f'r_cO_limitTP_ERROR::{thisErrorMessage}\n'
    # close================================================================close
    elif tv_orderAction == "order_close":
        try:
            # kill position (opposite of the market that was created above)
            r1 = exchange.createOrder(symbol_phemex, 'Market', _side_market, int_amountContracts, None, 
                                      {'posSide': _posSide, 'reduceOnly': True})
            # kill active # no longer needed--above takes care of it
            # r2 = exchange.cancel_all_orders(symbol_phemex, params={'untriggered': False, 'posSide': _posSide})
            # kill conditional # no longer needed--above takes care of it
            # r3 = exchange.cancel_all_orders(symbol_phemex, params={'untriggered': True, 'posSide': _posSide})
            someSTring += f'''
                r_cancel:::::::{r1}
                '''
        except Exception as e:
            thisErrorMessage = str(e)
            someSTring += f'r_cancel::{thisErrorMessage}\n'
    else:
        someSTring += (f"error in tv_orderAction::::{tv_orderAction}\n") 




    return someSTring

print("this print is outside of fn_pSAR_openClose(request)")

