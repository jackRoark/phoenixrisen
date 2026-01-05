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
                  f"tv_timeBarClos::{tv_timeBarClose}\n" 
                 )

    # some manual vars
    thisSubAcct = 'gift' 
    deltaPNL    = 5.26   
    
    #region: exchange, symbol_phemex, tp/sl
    exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
    symbol_phemex = fn_phemexSymbolFromTVsymbol(tv_ticker)
    # just ballpark, to have something to manipulate
    sign     = 1 if tv_side == 'long' else -1
    price_tp = tv_close * (1 + sign * (deltaPNL / 100)) # increase if long
    price_sl = tv_close * (1 - sign * (deltaPNL / 100))
    #endregion

    someSTring += (f"thisSubAcct::::{thisSubAcct}\n" +
                       f"deltaPNL:::::::{deltaPNL}\n" +
                       f"symbol_phemex::{symbol_phemex}\n" +
                       f"price_tp:::::::{price_tp}\n" +
                       f"price_sl:::::::{price_sl}\n"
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



    return someSTring

print("this print is outside of fn_pSAR_openClose(request)")

