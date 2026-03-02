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
    tv_close        = jsonFromTV.get("price_close", 0.0) # for estimate contractQty
    tv_st           = jsonFromTV.get("price_st", 0.0) # for sl00
    tv_ticker       = jsonFromTV.get("ticker")  
    tv_timeBarClose = jsonFromTV.get("timeClose")  
    tv_atrp         = jsonFromTV.get("atrp", 0.0)
    print('this print is INSIDE of fn_pSAR_openClose(request)')
    
    someSTring = (f"fn_pSAR_openClose(request) just runded\n" +
                  f"tv_orderAction:::{tv_orderAction }\n" +
                  f"tv_side       :::{tv_side        }\n" +
                  f"tv_close      :::{tv_close       }\n" +
                  f"tv_st         :::{tv_st          }\n" +
                  f"tv_ticker     :::{tv_ticker      }\n" +
                  f"tv_timeBarClose::{tv_timeBarClose}\n" +
                  f"tv_atrp::::::::::{tv_atrp}\n" 
                 )

    thisSubAcct     = 'gift' 
    symbol_phemex   = fn_phemexSymbolFromTVsymbol(tv_ticker)
    coinAlreadyLive = fn_positionAlreadyOpen(symbol_phemex, thisSubAcct)

    someSTring += (f"symbol_phemex::::{symbol_phemex}\n" +
                   f"coinAlreadyLive::{coinAlreadyLive}\n")
    
    # don't pyramid
    if tv_orderAction == "order_open" and coinAlreadyLive:
        # exit completely
        return someSTring
    # don't close non-existent order
    elif tv_orderAction == "order_close" and not coinAlreadyLive:
        return someSTring
    else:
        # proceed below
        pass

    percentOfAccount = 0.01 # of the amount hardcoded in fns_ccxt; 1% for each third, * 3 for market entry
    
    # avoid api/reequests calls if order_close
    if tv_orderAction == "order_close":
        int_amountContracts = 1_000_000
    else:
        int_amountContracts = fn_contractQty(symbol_phemex, tv_close, percentOfAccount, thisSubAcct)

    someSTring += (f"int_amountContracts::{int_amountContracts}\n")
    
    exchange, _, _ = fn_getExchangeForThisSubAcct(thisSubAcct)
    
    #region: hedge & lev
    # avoid api/reequests calls if order_close
    if tv_orderAction == "order_open":
        # 1.) oneway/hedged-------------------------------------------------------------
        this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
        # 2.) leverage (cross and max leverage)-----------------------------------------
        params = {'hedged': True}
        setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
        this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
        someSTring += f'setThisLev::{str(setThisLev)}\n'
    #endregion



    # this is just a safetly sl from the onset, not very close from the inaccurate 
    # tv_close, which is go get overwritten by websocket-initiated sl
    # deltaTP1 = 1.26
    # deltaTP2 = 2.52
    # deltaSL1 = tv_atrp * 5 # don't want to be too close to tv_close
    # sign = 1 if tv_side == 'long' else -1
    # price_tp1 = tv_close * (1 + sign * (deltaTP1 / 100)) # increase if long
    # price_tp2 = tv_close * (1 + sign * (deltaTP2 / 100)) # increase if long
    # price_sl = tv_close * (1 - sign * (deltaSL1 / 100))
    import hashlib
    import base64
    def tiny4(n: int) -> str:
        h = hashlib.blake2s(str(n).encode(), digest_size=3).digest()  # 3 bytes = 24 bits
        s = base64.urlsafe_b64encode(h).decode().rstrip("=")
        return s[:4]  # force 4 chars
    tiny4_ = tiny4(tv_timeBarClose)
    atrP_str = f'{tv_atrp:.2f}'
    price_sl = tv_st
    st_str   = f'{tv_st:.6f}'
    someSTring += (f"price_sl00::{price_sl}\n") 
    someSTring += (f"tv_st:::::::{tv_st}\n") 
    someSTring += (f"st_str::::::{st_str}\n") 
    
    # close/open; short/long ===================================================
    if tv_orderAction == "order_open":
        if tv_side == 'long':
            _side_market = "Buy"
            _posSide     = 'Long'
            # _side_limit  = "Sell"
        elif tv_side == 'short':
            _side_market = "Sell"
            _posSide     = 'Short'
            # _side_limit  = "Buy"
        else:
            someSTring += (f"error in tv_side::::{tv_side}\n") 
        params = {'posSide': _posSide, 
                  # now coming from websocket
                  'stopLoss': {
                        'triggerPrice': price_sl,
                        'clOrdID': 'M' + _side_market[:1] + 'SL_' + symbol_phemex.removesuffix('USDT') + '_' + tiny4_},  #-->not appearing in request response
                  'clOrdID': 'M' + _side_market[:1] + 'E_' + symbol_phemex.removesuffix('USDT') + '_' + tiny4_ + '_' + st_str, # [M]arket [B]uy [E]ntry, 
                  'reduceOnly': False}
    elif tv_orderAction == "order_close":
        if tv_side == 'long':
            _side_market = "Sell" # opposite from order_open to close the position
            _posSide     = 'Long' # not opposite 
        elif tv_side == 'short':
            _side_market = "Buy"  # opposite from order_open to close the position 
            _posSide     = 'Short'# not opposite 
        else:
            someSTring += (f"error in tv_side::::{tv_side}\n") 
        params = {'posSide': _posSide, 
                  'clOrdID': 'M' + _side_market[:1] + 'C1_' + symbol_phemex.removesuffix('USDT') + '_' + tiny4_ + '_' + st_str, # [M]arket [S]ell [C]lose, 
                  'reduceOnly': True}
    else:
        someSTring += (f"error in tv_orderAction::::{tv_orderAction}\n") 

    # entry, exit========================================================
    type   = "Market"
    side   = _side_market
    amount = int_amountContracts
    price  = None
    params = params
    try:
        r_cO_market_open_or_close = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
        ordStatus  = r_cO_market_open_or_close['info']['ordStatus']
        clOrdID    = r_cO_market_open_or_close['info']['clOrdID']
        someSTring += f'''
        r_cO_market_open_or_close__clOrdID::::{clOrdID}
        r_cO_market_open_or_close__ordStatus::{ordStatus}
            '''
    except Exception as e:
        thisErrorMessage = str(e)
        someSTring += f'r_cO_market_open_or_close_ERROR::{thisErrorMessage}\n'

    return someSTring

print("this print is outside of fn_pSAR_openClose(request)")

