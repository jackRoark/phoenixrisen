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
async def fn_addTPs(f_coin, f_side, f_size, f_execPrice):
    coin       = (f_coin).upper() # |||||**222222222||||||||||||||||||||||||||||||||||
    tv_side    = f_side          # |||||**33333333333||||||||||||||||||||||||||||||||
    size       = float(f_size)        # this will be from websocket_  |||||**4444444444444||||||
    size_str   = str(f_size) 
    execPrice  = float(f_execPrice)  # this will be from websocket_  |||||**4444444444444||||||
    deltaTP1   = 1.26 # 1.26
    deltaTP2   = 2.52 # 2.52

    symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
    # mark          = get_price(symbol_phemex)
    
    #region: someSTring
    someSTring = (
        f"thisSubAcct::::{thisSubAcct}  \n" +
        f"symbol_phemex::{symbol_phemex}\n" +
        f"tv_side::::::::{tv_side}      \n" +
        f"size:::::::::::{size}         \n" +
        f"size_str:::::::::::{size_str} \n" +
        f"execPrice::::::{execPrice}    \n" +
        f"deltaTP1:::::::{deltaTP1}     \n" +
        f"deltaTP2:::::::{deltaTP2}     \n" 
                )
    #endregion
    
    #region: tp/sl based on execPrice--------------------------------------------
    sign = 1 if tv_side == 'Buy' else -1 # coming from websocket--don't use long/short anymore, use Buy/Sell
    price_tp1 = execPrice * (1 + sign * (deltaTP1 / 100)) # price_tp1 already set to INCREASE from execPrice if long (minus sign will decrease, for short)
    price_tp2 = execPrice * (1 + sign * (deltaTP2 / 100)) # price_tp2 already set to INCREASE from execPrice if long (minus sign will decrease, for short)
    #endregion
    #region close/open; short/long, tp1/tp2=========================================
    if tv_side == 'Buy':
        _side_market = "Buy"
        _posSide     = 'Long'
        _side_limit  = "Sell"
    elif tv_side == 'Sell':
        _side_market = "Sell"
        _posSide     = 'Short'
        _side_limit  = "Buy"
    else:
        raise ValueError(f"Invalid tv_side value: '{tv_side}'. Expected 'Buy' or 'Sell'.")

    # mark douglas        
    # size1 = size * 1/3 # 0.53
    # size2 = size * 1/3 # 0.14
    # size3 is for the runners
    size1 = size * 1/2 
    size2 = size * 1/2 

    #region: someSTring
    someSTring += (
        f"execPrice::{execPrice}\n" +
        f"price_tp1::{price_tp1}\n" +
        f"price_tp2::{price_tp2}\n" +
        f"size:::::::{size}     \n" +
        f"size1::::::{size1}    \n" +
        f"size2::::::{size2}    \n"
    )
    #endregion
                   
    # TPs ======================================================================
    type    = "Limit"
    side    = _side_limit
    amount1 = size1
    amount2 = size2
    price1  = price_tp1
    price2  = price_tp2
    clOrdID1 = ('L1' + side[:1] + '_' + 'tp1' + '_' + # [L]imit [1|2] [B]uy 
                symbol_phemex.removesuffix("USDT") + '_' + tiny4_ + '_' + 
                size_str)
    clOrdID2 = ('L2' + side[:1] + '_' + 'tp2' + '_' + 
                symbol_phemex.removesuffix("USDT") + '_' + tiny4_ + '_' + 
                size_str)
    params1 = {
        'posSide': _posSide,
        'clOrdID': clOrdID1,
        "triggerType": "ByLastPrice", 
        'closeOnTrigger': True
    }
    params2 = {
        'posSide': _posSide,
        'clOrdID': clOrdID2,
        "triggerType": "ByLastPrice", 
        'closeOnTrigger': True
    }

    try:
        r_cO_limitTP1 = exchange.createOrder(symbol_phemex, type, side, amount1, price1, params1)
        r_cO_limitTP2 = exchange.createOrder(symbol_phemex, type, side, amount2, price2, params2)
        someSTring += (
            f"r_cO_limitTP1::{r_cO_limitTP1['info']['clOrdID']}\n"   +
            f"r_cO_limitTP1::{r_cO_limitTP1['info']['ordStatus']}\n" +
            f"r_cO_limitTP2::{r_cO_limitTP2['info']['clOrdID']}\n"   +
            f"r_cO_limitTP2::{r_cO_limitTP2['info']['ordStatus']}\n"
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
async def fn_addSLs(f_coin, f_posSide, f_size, f_basePrice, f_clOrdID=None): # f_execPrice is priceRp now
    # f_basePrice--what to base the SL on. execPriceRp for market entry and pricePp for TPs that hit

    coin        = f_coin
    # tv_side     = f_side # from websocket it's "Buy"/"Sell"
    posSide_    = f_posSide
    # size        = float(f_size)                    
    # sizeStop    = float(f_clOrdID.rsplit("_", 1)[1]) - size
    sizeStop    = float(f_size)     
    # execPrice   = None # float(f_execPrice) using priceRp_ now
    # priceRp_    = float(f_priceRp)
    basePrice   = float(f_basePrice)
    
    ## # if market entry, first sl is atrP
    ## if f_clOrdID is not None:
    ##     deltaSL = float(f_clOrdID.rsplit("_", 1)[1]) * 1.25 # just a 1/4 more than an atr
    ## # else it's breaken for tp1, etc
    ## else:
    ##     deltaSL = 1.26
    ## 
    # if market entry, send SL0
    if f_clOrdID[0:1:1] == 'M':
        # deltaSL = float(f_clOrdID.rsplit("_", 1)[1]) * 1.25 # just a 1/4 more than an atr
        deltaSL = float(f_clOrdID.rsplit("_", 1)[1]) * 4
        slNumber = '0'
    # if TP limit fill, send SL1,2
    elif f_clOrdID[0:1:1] == 'L':
        slNumber = f_clOrdID[1:2:1]
        deltaSL = 1.26
    else:
        raise ValueError(f"where you from?")
    
    symbol_phemex   = fn_phemexSymbolFromTVsymbol(coin)
    
    # deltaSL       = f_clOrdID # % down from tp -->1.26 breakeven on first, and _ on second
    ## bars5back     = get_price_last_5(symbol_phemex)    # not used currently
    ## bars5back_max = max(v for v in bars5back if v > 0) # not used currently
    ## bars5back_min = min(v for v in bars5back if v > 0) # not used currently
    
    someSTring = (
        f"thisSubAcct::::{thisSubAcct}   \n" +
        f"symbol_phemex::{symbol_phemex} \n" +
        f"posSide_:::::::{posSide_}      \n" +
        f"sizeStop:::::::{sizeStop}      \n" +
        f"f_clOrdID::::::{f_clOrdID}     \n" +
        f"basePrice::::::{basePrice}     \n" +
        f"deltaSL::::::::{deltaSL}       \n" #+
        )
        # f"bars5back_max::{bars5back_max} \n" +
        # f"bars5back_min::{bars5back_min} \n" 
    #region: sl based tp that just won =========================
    ## # based on execPrice-----------------------------------------------------
    ## sign = 1 if tv_side == 'Buy' else -1 # coming from websocket--don't use long/short anymore, use Buy/Sell
    ## price_sl = execPrice * (1 + sign * (deltaSL / 100)) # increase if long
    ## # based on bars5back-----------------------------------------------------
    ## sign, posSide_, price_sl = (1, 'Short', bars5back_min) if tv_side == 'Buy' else (-1, 'Long', bars5back_max)
    ##  based on priceRp² to get breakeven----------------------------------------
    ## ign, posSide_ = (1, 'Short') if tv_side == 'Buy' else (-1, 'Long') # coming from websocket--don't use long/short anymore, use Buy/Sell
    ## rice_sl = priceRp_ * (1 - sign * (deltaSL / 100)) # decrease from tp trigger if long
    #endregion
    
    #region: so for SLs vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    # (for SLs only: if market created, clOrdID is coming along too; if tp hit, clOrdID defaults to none)
    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    ## IF market created...
    ## if f_clOrdID is not None:    
    ##     # ...and you just bought the long (incoming is BUY LONG), you want to SELL LONG on the SL (and sign should be negative)
    ##     if tv_side == BUY and posSide LONG:
    ##         stop's side    = "Sell" 
    ##         stop's posSide = "Long"
    ##     # ...or you just sold the short (incoming is SELL SHORT), you want to BUY SHORT on the SL (and sign should be positive)
    ##     elif tv_size == SELL and posSide SHORT:
    ##         stop's side    = "Buy" 
    ##         stop's posSide = "Short"
    ## 
    ## IF tp hit...
    ## elif f_clOrdID is None:    
    ##     # ...and you just sold the long (incoming is SELL LONG), you want to SELL LONG on the SL (and sign should be negative)
    ##     if tv_side == SELL and posSide LONG:
    ##         stop's side    = "Sell" 
    ##         stop's posSide = "Long"
    ##     # ...or you just bought the short (incoming is BUY SHORT), you want to BUY SHORT on the SL (and sign should be positive)
    ##     elif tv_size == BUY and posSide SHORT:
    ##         stop's side    = "Buy" 
    ##         stop's posSide = "Short"

    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    #endregion ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    # YOU DON'T NEED THE SIDE....JUST THE POSsIDE AND THE FACT THAT IT'S an SL YOU WANT!
    sign, side_ = (1, 'Sell') if posSide_ == 'Long' else (-1, 'Buy') # if long, Sell the Long...
    price_sl = basePrice * (1 - sign * (deltaSL / 100)) # price_sl already set to DECREASE from basePrice if long (minus sign will increase, for short)

    type    = "Stop"
    side    = side_
    amount  = sizeStop
    price   = None
    # posSide_ = see above
    clOrdID_sl = ('S' + side[:1] + '_sl' + slNumber + '_' + 
                symbol_phemex.removesuffix("USDT") + '_' + tiny4_ + '_' + 
            str(sizeStop)
                )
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
        string_for_log += f"{f_coin}, {f_posSide}, size::{f_size}, basePrice::{basePrice}, price_sl::{price_sl}, deltaSL::{deltaSL}, f_clOrdID::{f_clOrdID}"
    except Exception as e:
        thisErrorMessage = str(e)
        someSTring += f'r_cO__stopS_ERROR::{thisErrorMessage}\n'
        string_for_log  = f"{str(fn_epochIso('now_iso'))[5:26:1]}, "
        string_for_log += f"{thisErrorMessage}, "
        string_for_log += f"{clOrdID_sl}, "
        string_for_log += f"{f_coin}, {f_posSide}, size::{f_size}, basePrice::{basePrice}, price_sl::{price_sl}, deltaSL::{deltaSL}, f_clOrdID::{f_clOrdID}"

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

