# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# functions that will be used by
# ordersCreating\manual\localWebsockets\websocket_entryCurrentLive.py
# etc
# originals:
#    tp1,tp2: ordersCreating\manual\tp1_t2_limits.py
#    sl1,sl2: ordersCreating\manual\sl.py
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import fn_epochIso, tiny4
sys.path.append(str(Path(__file__).resolve().parents[2] / 'gcf_pSAR'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fn_contractQty, fns_misc (fn_phemexSymbolFromTVsymbol)
sys.path.append(str(Path(__file__).resolve().parents[1] / 'tickshare'))
# from shared_price_reader import get_price_last_5


#region: log_file, tiny4, sub-acct, exchange -------------------------------------------------------
log_file = open("ordersCreating\manual\localWebsockets\log_fn_addTPs.txt", "a")
def fn_logResult(result):
    log_file.write(f"{result}\n")
    log_file.flush()  # Instant write, no buffering delay
tiny4_ = tiny4(fn_epochIso('now_epoch'))
thisSubAcct     = 'gift'            
exchange, _, _  = fn_getExchangeForThisSubAcct(thisSubAcct)
#endregion

# TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TP 
async def fn_addTPs(f_coin, f_side, f_size, f_execPrice, f_clOrdID):
    coin       = (f_coin).upper() # |||||**222222222||||||||||||||||||||||||||||||||||
    tv_side    = f_side           # |||||**33333333333||||||||||||||||||||||||||||||||
    size       = float(f_size)    # this will be from websocket_  |||||**4444444444444||||||
    size_str   = str(f_size) 
    execPrice  = float(f_execPrice)  # this will be from websocket_  |||||**4444444444444||||||
    # deltaTP1   = 1.26 # 1.26
    # deltaTP2   = 2.52 # 2.52
    price_st      = float(f_clOrdID.rsplit("_", 1)[1])

    rr_tp1 = 0.5
    rr_sl2 = 0.15 # generated when above tp rr hit

    rr_tp2 = 1.1
    rr_sl3 = 0.23 # generated when above tp rr hit

    rr_tp3 = 1.7
    rr_sl4 = 1.26 # generated when above tp rr hit
    
    symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
    # mark          = get_price(symbol_phemex)
    
    #region: someSTring
    someSTring = (
        f"thisSubAcct::::{thisSubAcct}  \n" +
        f"symbol_phemex::{symbol_phemex}\n" +
        f"tv_side::::::::{tv_side}      \n" +
        f"size:::::::::::{size}         \n" +
        f"size_str:::::::{size_str}     \n" +
        f"execPrice::::::{execPrice}    \n" +
        f"price_st:::::::{price_st}     \n" +
        f"rr_tp1:::::::::{rr_tp1}       \n" +
        f"rr_tp2:::::::::{rr_tp2}       \n" +
        f"rr_sl2:::::::::{rr_sl2}       \n" 
        )
    #endregion
    
    #region close/open; short/long, tp1/tp2=========================================
    if tv_side == 'Buy':
        _side_market = "Buy"
        _posSide     = 'Long'
        _side_limit  = "Sell"
        # tp=entry + [ (entry-sl) * rr ]
        ## price_tp1 = execPrice + ( (execPrice-price_st) * rr_tp1 )
        ## price_tp2 = execPrice + ( (execPrice-price_st) * rr_tp2 )
        ## price_sl1 = execPrice + ( (execPrice-price_st) * rr_sl1 )
        ## price_sl1_str = str(round(price_sl1, 6))
        
        price_tp1 = execPrice + ( (execPrice-price_st) * rr_tp1 )
        price_sl2 = execPrice + ( (execPrice-price_st) * rr_sl2 )
        price_sl2_str = str(round(price_sl2, 6))
        
        price_tp2 = execPrice + ( (execPrice-price_st) * rr_tp2 )
        price_sl3 = execPrice + ( (execPrice-price_st) * rr_sl3 )
        price_sl3_str = str(round(price_sl3, 6))
        
        price_tp3 = execPrice + ( (execPrice-price_st) * rr_tp3 )
        price_sl4 = execPrice + ( (execPrice-price_st) * rr_sl4 )
        price_sl4_str = str(round(price_sl4, 6))
    elif tv_side == 'Sell':
        _side_market = "Sell"
        _posSide     = 'Short'
        _side_limit  = "Buy"
        # tp=entry - [ (sl-entry) * rr ]
        ## price_tp1 = execPrice - ( (price_st-execPrice) * rr_tp1 )
        ## price_tp2 = execPrice - ( (price_st-execPrice) * rr_tp2 )
        ## price_sl1 = execPrice - ( (price_st-execPrice) * rr_sl1 )
        ## price_sl1_str = str(round(price_sl1, 6))
        
        price_tp1 = execPrice - ( (price_st-execPrice) * rr_tp1 )
        price_sl2 = execPrice - ( (price_st-execPrice) * rr_sl2 )
        price_sl2_str = str(round(price_sl2, 6))
        
        price_tp2 = execPrice - ( (price_st-execPrice) * rr_tp2 )
        price_sl3 = execPrice - ( (price_st-execPrice) * rr_sl3 )
        price_sl3_str = str(round(price_sl3, 6))
        
        price_tp3 = execPrice - ( (price_st-execPrice) * rr_tp3 )
        price_sl4 = execPrice - ( (price_st-execPrice) * rr_sl4 )
        price_sl4_str = str(round(price_sl4, 6))
    else:
        raise ValueError(f"Invalid tv_side value: '{tv_side}'. Expected 'Buy' or 'Sell'.")

    # mark douglas        
    # size1 = size * 1/3 # 0.53
    # size2 = size * 1/3 # 0.14
    # size3 is for the runners
    size1 = size * 0.10
    size2 = size * 1/2 * 1.10 # 50% + 10% buffer -->I guess you'd only need it on the first one
    size3 = size * 1/2 * 1.10

    #region: someSTring
    someSTring += (
        f"price_tp1::{price_tp1}\n" +
        f"price_tp2::{price_tp2}\n" +
        f"price_sl2::{price_sl2}\n" +
        f"size:::::::{size}     \n" +
        f"size1::::::{size1}    \n" +
        f"size2::::::{size2}    \n" +
        f"price_sl2_str::{price_sl2_str}\n"
    )
    #endregion
                   
    # TPs ======================================================================
    type    = "Limit"
    side    = _side_limit
    amount1 = size1
    amount2 = size2
    amount3 = size3
    price1  = price_tp1
    price2  = price_tp2
    price3  = price_tp3
    
    # append the SL # of the following tp to extract when this one is hit
    clOrdID1 = ('L1' + side[:1] + '_' + 'tp1' + '_' +  symbol_phemex.removesuffix("USDT") + '_' + tiny4_ + '_' + size_str + '_' + price_sl2_str)
    clOrdID2 = ('L2' + side[:1] + '_' + 'tp2' + '_' +  symbol_phemex.removesuffix("USDT") + '_' + tiny4_ + '_' + size_str + '_' + price_sl3_str)
    clOrdID3 = ('L3' + side[:1] + '_' + 'tp3' + '_' +  symbol_phemex.removesuffix("USDT") + '_' + tiny4_ + '_' + size_str + '_' + price_sl4_str)
    params1 = {'posSide': _posSide, 'clOrdID': clOrdID1, "triggerType": "ByLastPrice", 'closeOnTrigger': True}
    params2 = {'posSide': _posSide, 'clOrdID': clOrdID2, "triggerType": "ByLastPrice", 'closeOnTrigger': True}
    params3 = {'posSide': _posSide, 'clOrdID': clOrdID3, "triggerType": "ByLastPrice", 'closeOnTrigger': True}

    try:
        r_cO_limitTP1 = exchange.createOrder(symbol_phemex, type, side, amount1, price1, params1)
        r_cO_limitTP2 = exchange.createOrder(symbol_phemex, type, side, amount2, price2, params2)
        r_cO_limitTP3 = exchange.createOrder(symbol_phemex, type, side, amount3, price3, params3)
        someSTring += (
            f"r_cO_limitTP1::{r_cO_limitTP1['info']['clOrdID']}\n"   +
            f"r_cO_limitTP1::{r_cO_limitTP1['info']['ordStatus']}\n" +
            f"r_cO_limitTP2::{r_cO_limitTP2['info']['clOrdID']}\n"   +
            f"r_cO_limitTP2::{r_cO_limitTP2['info']['ordStatus']}\n" +
            f"r_cO_limitTP3::{r_cO_limitTP3['info']['clOrdID']}\n"   +
            f"r_cO_limitTP3::{r_cO_limitTP3['info']['ordStatus']}\n"
            )
        string_for_log  = f"{str(fn_epochIso('now_iso'))[5:26:1]}, "
        string_for_log += f"{r_cO_limitTP1['info']['ordStatus']}, "
        string_for_log += f"{f_coin}, {f_side}, {f_size}, {size1}, {size2}, {f_execPrice}, {price_tp1}, {price_tp2}"
    except Exception as e:
        thisErrorMessage = str(e)
        someSTring += f'r_cO_limitTP_ERROR::{thisErrorMessage}\n'
        string_for_log  = f"{str(fn_epochIso('now_iso'))[5:26:1]}, "
        string_for_log += f"{thisErrorMessage}, "
        string_for_log += f"{f_coin}, {f_side}, {f_size}, {size1}, {size2}, {f_execPrice}, {price_tp1}, {price_tp2}"
    
    return someSTring, string_for_log

# SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL  SL 
async def fn_addSLs(f_coin, f_posSide, f_size, f_clOrdID): # f_execPrice is priceRp now
    # f_basePrice--what to base the SL on. execPriceRp for market entry and pricePp for TPs that hit

    coin        = f_coin
    # tv_side     = f_side # from websocket it's "Buy"/"Sell"
    posSide_    = f_posSide
    # size        = float(f_size)                    
    # sizeStop    = float(f_clOrdID.rsplit("_", 1)[1]) - size
    sizeStop    = float(f_size)     
    # execPrice   = None # float(f_execPrice) using priceRp_ now
    # priceRp_    = float(f_priceRp)
    # basePrice   = float(f_basePrice)
    price_sl_str = f_clOrdID.rsplit("_", 1)[1]
    price_sl     = float(price_sl_str)
    
    symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)    
    someSTring = (
        f"thisSubAcct::::{thisSubAcct}   \n" +
        f"symbol_phemex::{symbol_phemex} \n" +
        f"posSide_:::::::{posSide_}      \n" +
        f"sizeStop:::::::{sizeStop}      \n" +
        f"f_clOrdID::::::{f_clOrdID}     \n" +
        f"price_sl_str::{price_sl_str} \n" +
        f"price_sl::::::{price_sl}     \n"
        )
    
    # YOU DON'T NEED THE SIDE....JUST THE POSsIDE AND THE FACT THAT IT'S an SL YOU WANT!
    sign, side_ = (1, 'Sell') if posSide_ == 'Long' else (-1, 'Buy') # if long, Sell the Long...
    # price_sl = basePrice * (1 - sign * (deltaSL / 100)) # price_sl already set to DECREASE from basePrice if long (minus sign will increase, for short)

    type    = "Stop"
    side    = side_
    amount  = sizeStop
    price   = None
    # posSide_ = see above
    clOrdID_sl = ('S' + side[:1] + '_sl_' + 
                symbol_phemex.removesuffix("USDT") + '_' + tiny4_ + '_' + 
                str(sizeStop) + '_' + price_sl_str)
    params = {
        'posSide': posSide_,
        'clOrdID': clOrdID_sl,
        # "triggerType": "ByLastPrice", who cares
        # 'closeOnTrigger': True, # even when commented, all other active orders (e.g., take-profits, other stops, or limits) got canceled
        'stopPx':  price_sl,
        'reduceOnly': True, # redundant, won't go through if size > size
    }
    someSTring += (f"price_sl::{price_sl}\n" +
                   f"clOrdID_sl::{clOrdID_sl}\n" +
                   f"params::::{params}\n" 
                )
    print("someSTring from markDouglas, fn_addSLs, just before createOrder::", someSTring)
    try:
        r_cO_stopSL_ = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
        someSTring += f'''
            r_cO_stopSL_clOrdID::::{r_cO_stopSL_['info']['clOrdID']}
            r_cO_stopSL_ordStatus::{r_cO_stopSL_['info']['ordStatus']}'
        '''
        string_for_log  = f"{str(fn_epochIso('now_iso'))[5:26:1]}, "
        string_for_log += f"{r_cO_stopSL_['info']['ordStatus']}, "
        string_for_log += f"{clOrdID_sl}, "
        string_for_log += f"{f_coin}, {f_posSide}, size::{f_size}, price_sl::{price_sl}, f_clOrdID::{f_clOrdID}, clOrdID_sl::{clOrdID_sl}"
    except Exception as e:
        thisErrorMessage = str(e)
        someSTring += f'r_cO__stopS_ERROR::{thisErrorMessage}\n'
        string_for_log  = f"{str(fn_epochIso('now_iso'))[5:26:1]}, "
        string_for_log += f"{thisErrorMessage}, "
        string_for_log += f"clOrdID_sl::{clOrdID_sl}, "
        string_for_log += f"{f_coin}, {f_posSide}, size::{f_size}, f_clOrdID::{f_clOrdID}"

    return someSTring, string_for_log

# CLOSE now, CLOSE now, CLOSE now, CLOSE now, CLOSE now, CLOSE now, CLOSE now, CLOSE now, CLOSE now, CLOSE now, CLOSE now
async def fn_closeNow(f_coin, f_side, f_posSide):

    params = {'posSide': f_posSide, 
              'clOrdID': 'M' + f_side[:1] + 'C2_' + f_coin.removesuffix('USDT') + '_' + tiny4_, # [M]arket [S]ell [C]lose,  + '_' + atrP_str
              'reduceOnly': True}
    type   = "Market"
    side   = f_side
    amount = 1_000_000
    price  = None
    params = params
    try:
        r_cO_market_close = exchange.createOrder(f_coin, type, side, amount, price, params)
        ordStatus  = r_cO_market_close['info']['ordStatus']
        clOrdID    = r_cO_market_close['info']['clOrdID']
        someSTring = f'''
        r_cO_market_close__clOrdID::::{clOrdID}
        r_cO_market_close__ordStatus::{ordStatus}
            '''
        string_for_log  = f"{str(fn_epochIso('now_iso'))[5:26:1]}, "
        string_for_log += f"{r_cO_market_close['info']['ordStatus']}, "
        string_for_log += f"{r_cO_market_close['info']['clOrdID']}, "
        string_for_log += f"{f_coin}, {f_posSide}"
    except Exception as e:
        thisErrorMessage = str(e)
        someSTring = f'r_cO_market_close_ERROR::{thisErrorMessage}\n'
        string_for_log  = f"{str(fn_epochIso('now_iso'))[5:26:1]}, "
        string_for_log += f"{thisErrorMessage}, "
        string_for_log += f"{f_coin}, {f_posSide}"

    return someSTring, string_for_log

import asyncio
if __name__ == "__main__":
    ## async def main():
    ##     # coming from websocket--don't use long/short anymore, use Buy/Sell
    ##                                                             #  side,size,execPrice from ws 
    ##     someSTring_, string_for_log_ = await fn_addSLs("WHITEWHALEUSDT", "Long", 63.7, 0.09292, "SSslWHITEWHALE_wau9_70.0")
    ##     fn_logResult(string_for_log_ + ", TESTING")
    ## asyncio.run(main())
    pass
# https://claude.ai/chat/236bfc00-74e9-4c95-894d-fb4e64278867

