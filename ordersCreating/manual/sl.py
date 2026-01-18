# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# manually set SL(s)
# from ordersCreating\manual\tp1_t2_limits.py
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[1] / 'gcf_pSAR'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fn_contractQty, fns_misc (fn_phemexSymbolFromTVsymbol)
sys.path.append(str(Path(__file__).resolve().parents[0] / 'tickshare'))
from shared_price_reader import get_price
#endregion
thisSubAcct      = 'gift' #||||||||||||**111111111||||||||||||||||||||||||||||||||||||||
coin             = ('hana').upper() # |||||**222222222||||||||||||||||||||||||||||||||||
tv_side          = 'short'          # |||||**33333333333||||||||||||||||||||||||||||||||
size             = 91.1  # this will be from websocket_positions  |||||**4444444444444||||||
deltaTP1         = 1.26
deltaTP2         = 2.52
deltaSL1         = 5.36

symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
mark          = get_price(symbol_phemex)
exchange      = fn_getExchangeForThisSubAcct(thisSubAcct)

someSTring = (f"coin   ::{symbol_phemex}\n" +
              f"tv_side::{tv_side      }\n" 
              )
#region: tp/sl based on mark--------------------------------------------
sign     = 1 if tv_side == 'long' else -1
price_tp1 = mark * (1 + sign * (deltaTP1 / 100)) # increase if long
price_tp2 = mark * (1 + sign * (deltaTP2 / 100)) # increase if long
# price_sl1 = mark * (1 + -sign * (deltaSL1 / 100)) # increase if long
price_sl1 = 1200
#endregion
#region close/open; short/long, tp1/tp2=========================================
if tv_side == 'long':
    _side_market = "Sell"
    _posSide     = 'Long'
    # _side_limit  = "Sell"
elif tv_side == 'short':
    _side_market = "Buy"
    _posSide     = 'Short'
    # _side_limit  = "Buy"
else:
    someSTring += (f"error in tv_side::::{tv_side}\n") 
    
size1 = size * 0.5 * 1.00001  # 50% + 10% buffer
size2 = size * 0.5 * 1.00001

someSTring += (f"thisSubAcct:::::{thisSubAcct}\n" +
                f"_side_market:::{_side_market}\n" +
                f"_posSide:::::::{_posSide    }\n" +
                f"symbol_phemex::{symbol_phemex}\n" +
                f"mark:::::::::::{mark}\n" +
                f"price_sl1::::::{price_sl1}\n" +
                f"size:::::::::::{size}\n" +
                f"size1::::::::::{size1}\n"
                f"size2::::::::::{size2}\n"
                )
# tp======================================================================tp
# print(someSTring)
# quit()
type    = "Market"
side    = _side_market
amount1 = size1
amount2 = size2
# price1  = price_tp1
price1  = price_sl1
price1  = None
# price2  = price_tp2
spacetime = str(fn_epochIso('now_epoch'))
params1 = {
    'posSide': _posSide,
    'clOrdID': 'SL1' + side[:1] + 'tp' + symbol_phemex + spacetime, # [L]imit [B]uy 
    "triggerType": "ByLastPrice", 
    # 'closeOnTrigger': True,    
    'stopPx': price1,
    'reduceOnly': True,
    
}
params2 = {
    'posSide': _posSide,
    'clOrdID': 'L2' + side[:1] + 'tp' + symbol_phemex + spacetime, # [L]imit [B]uy 
    "triggerType": "ByLastPrice", 
    'closeOnTrigger': True
}

try:
    r_cO_limitTP1 = exchange.createOrder(symbol_phemex, type, side, amount1, price1, params1)
    # r_cO_limitTP2 = exchange.createOrder(symbol_phemex, type, side, amount2, price2, params2)
    someSTring += f'''
r_cO_limitTP1:::::::::::{r_cO_limitTP1['info']['clOrdID']}
r_cO_limitTP1:::::::::::{r_cO_limitTP1['info']['ordStatus']}'
        '''
except Exception as e:
    thisErrorMessage = str(e)
    someSTring += f'r_cO_limitTP_ERROR::{thisErrorMessage}\n'

print(someSTring)