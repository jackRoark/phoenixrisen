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
from myFunctions import fn_epochIso, short4
sys.path.append(str(Path(__file__).resolve().parents[2] / 'gcf_pSAR'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fn_contractQty, fns_misc (fn_phemexSymbolFromTVsymbol)
sys.path.append(str(Path(__file__).resolve().parents[1] / 'tickshare'))
from shared_price_reader import get_price_last_5

#region: log_file---------------------------------------------------------------
log_file = open("ordersCreating\manual\localWebsockets\log_fn_addTPs.txt", "a")
import time
def fn_logResult(result):
    if result:
        log_file.write(f"{result}\n")
        log_file.flush()  # Instant write, no buffering delay
    else:
        timestamp = time.strftime("%H:%M:%S")
        log_file.write(f"{timestamp} ❌ TP FAILED\n")
        log_file.flush()
#endregion

# TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TPs TP 
async def fn_addTPs(f_coin, f_side, f_size, f_execPrice):
    thisSubAcct= 'gift' #||||||||||||**111111111||||||||||||||||||||||||||||||||||||||
    coin       = (f_coin).upper() # |||||**222222222||||||||||||||||||||||||||||||||||
    tv_side    = f_side          # |||||**33333333333||||||||||||||||||||||||||||||||
    size       = float(f_size)        # this will be from websocket_  |||||**4444444444444||||||
    size_str   = str(f_size) 
    execPrice  = float(f_execPrice)  # this will be from websocket_  |||||**4444444444444||||||
    deltaTP1   = 1.26 # 1.26
    deltaTP2   = 2.52 # 2.52

    symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
    # mark          = get_price(symbol_phemex)
    exchange, _, _  = fn_getExchangeForThisSubAcct(thisSubAcct)

    someSTring = (
        f"thisSubAcct::::{thisSubAcct}  \n" +
        f"symbol_phemex::{symbol_phemex} \n" +
        f"tv_side::::::::{tv_side}       \n" +
        f"size:::::::::::{size}          \n" +
        f"size_str:::::::::::{size_str}          \n" +
        f"execPrice::::::{execPrice}      \n" +
        f"deltaTP1:::::::{deltaTP1}      \n" +
        f"deltaTP2:::::::{deltaTP2}      \n" 
                )
    #region: tp/sl based on execPrice--------------------------------------------
    sign = 1 if tv_side == 'Buy' else -1 # coming from websocket--don't use long/short anymore, use Buy/Sell
    price_tp1 = execPrice * (1 + sign * (deltaTP1 / 100)) # increase if long
    price_tp2 = execPrice * (1 + sign * (deltaTP2 / 100)) # increase if long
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
        someSTring += (f"error in tv_side::::{tv_side}\n") 
        print(someSTring)
        _side_market = "foo"
        _posSide     = "bar"
        _side_limit  = "arch"
        print("!!!!!!!!!!!!!!!!!!!",_side_market)
        print("!!!!!!!!!!!!!!!!!!!",_posSide)
        print("!!!!!!!!!!!!!!!!!!!",_side_limit)

    # mark douglas        
    size1 = size * 0.53 # 1/3
    size2 = size * 0.14 # 1/3
    # size3 is for the runners

    someSTring += (
        f"execPrice::{execPrice}\n" +
        f"price_tp1::{price_tp1}\n" +
        f"price_tp2::{price_tp2}\n" +
        f"size:::::::{size}     \n" +
        f"size1::::::{size1}    \n" +
        f"size2::::::{size2}    \n"
    )
                   
    # TPs ======================================================================
    type    = "Limit"
    side    = _side_limit
    amount1 = size1
    amount2 = size2
    price1  = price_tp1
    price2  = price_tp2
    clOrdID1 = ('L1' + side[:1] + 'tp' + # [L]imit [1|2] [B]uy 
                symbol_phemex.rstrip("USDT") + '_' + short4(fn_epochIso('now_epoch')) + '_' + 
                size_str)
    clOrdID2 = ('L2' + side[:1] + 'tp' + 
                symbol_phemex.rstrip("USDT") + '_' + short4(fn_epochIso('now_epoch')) + '_' + 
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
async def fn_addSLs(f_coin, f_side, f_size, f_execPrice, f_clOrdID):

    thisSubAcct = 'gift'            
    coin        = f_coin
    tv_side     = f_side # from websocket it's "Buy"/"Sell"
    size        = float(f_size)     
    # sizeStop    = float(f_clOrdID.rsplit("_", 1)[1]) - size
    sizeStop    = size
    execPrice   = float(f_execPrice)
    
    symbol_phemex   = fn_phemexSymbolFromTVsymbol(coin)
    exchange, _, _  = fn_getExchangeForThisSubAcct(thisSubAcct)
    
    deltaSL1    = 3.60 # % down from tp
    bars5back     = get_price_last_5(symbol_phemex)
    bars5back_max = max(bars5back)
    bars5back_min = min(bars5back)
    
    someSTring = (
        f"thisSubAcct::::{thisSubAcct}   \n" +
        f"symbol_phemex::{symbol_phemex} \n" +
        f"tv_side::::::::{tv_side}       \n" +
        f"size:::::::::::{size}          \n" +
        f"execPrice::::::{execPrice}     \n" +
        f"deltaSL1:::::::{deltaSL1}      \n" +
        f"bars5back_max:::::::{bars5back_max}      \n" +
        f"bars5back_min:::::::{bars5back_min}      \n"
                )
    #region: sl based on execPrice of tp that just won =========================
    # sign = 1 if tv_side == 'Buy' else -1 # coming from websocket--don't use long/short anymore, use Buy/Sell
    sign, posSide_, price_sl = (1, 'Short', bars5back_min) if tv_side == 'Buy' else (-1, 'Long', bars5back_max)
    # price_sl = execPrice * (1 + sign * (deltaSL1 / 100)) # increase if long
    #endregion
    
    type    = "Stop"
    side    = tv_side
    amount  = sizeStop
    print(amount)
    price   = None
    # posSide_ = see above
    clOrdID_ = ('S' + side[:1] + 'sl' + 
                symbol_phemex.rstrip("USDT") + '_' + short4(fn_epochIso('now_epoch')) + '_' + 
                str(sizeStop)
                )
    params = {
        'posSide': posSide_,
        'clOrdID': clOrdID_,
        # "triggerType": "ByLastPrice", who cares
        # 'closeOnTrigger': True, # even when commented, all other active orders (e.g., take-profits, other stops, or limits) got canceled
        'stopPx':  price_sl,
        'reduceOnly': True, # redundant, won't go through if size > size
    }
    someSTring += (f"price_sl::{price_sl}\n" +
                   f"clOrdID_::{clOrdID_}\n" +
                   f"params::::{params}\n" 
                )

    try:
        r_cO_stopSL_ = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
        someSTring += f'''
            r_cO_stopSL_clOrdID::::{r_cO_stopSL_['info']['clOrdID']}
            r_cO_stopSL_ordStatus::{r_cO_stopSL_['info']['ordStatus']}'
        '''
        string_for_log  = f"{str(fn_epochIso('now_iso'))}, "
        string_for_log += f"{r_cO_stopSL_['info']['ordStatus']}, "
        string_for_log += f"{clOrdID_}, "
        string_for_log += f"{f_coin}, {f_side}, size::{size}, sizeStop::{sizeStop}, {f_execPrice}, {price_sl}"
    except Exception as e:
        thisErrorMessage = str(e)
        someSTring += f'r_cO__stopS_ERROR::{thisErrorMessage}\n'
        string_for_log  = f"{str(fn_epochIso('now_iso'))}, "
        string_for_log += f"{thisErrorMessage}, "
        string_for_log += f"{clOrdID_}, "
        string_for_log += f"{f_coin}, {f_side}, size::{size}, sizeStop::{sizeStop}, {f_execPrice}, {price_sl}"

    return someSTring, string_for_log





import asyncio
if __name__ == "__main__":
    async def main():
        # coming from websocket--don't use long/short anymore, use Buy/Sell
                                                                #  side,size,execPrice from ws 
        someSTring_, string_for_log_ = await fn_addTPs("METUSDT", "asdf", 70, 0.2820)
        fn_logResult(string_for_log_ + ", TESTING")
    asyncio.run(main())
# https://claude.ai/chat/236bfc00-74e9-4c95-894d-fb4e64278867    

