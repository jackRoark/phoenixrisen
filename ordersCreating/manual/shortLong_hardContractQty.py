#region: foo
################################################  
# enter sub-acct, side, coin, size, priceTrig
################################################  
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
#endregion  
thisSubAcct  = 'sieben' #|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| 
side         = 'short' # short long #|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| 
coin         = 'ondo' #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| 
size         = 112 * 2  #|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
priceTrig    = 0.8148 #|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
priceTrig_tp = 0.8078
priceTrig_sl = 0.8267
exchange       = fn_getExchangeForThisSubAcct(thisSubAcct)
messages       = 'prefix' 
symbol_phemex  = fn_phemexSymbolFromTVsymbol(coin)


#region: hedge & lev
# 1.) oneway/hedged-------------------------------------------------------------
this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
messages = messages + f'this_setPositionModeResponse::{this_setPositionModeResponse}<BR>\n'
# print(messages)

# 2.) leverage (cross and max leverage)-----------------------------------------
# params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2 # for oneway
params = {'hedged': True}
setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
# print(messages)
#endregion
#region: foo

if side == 'short':
    # 4.) the short-----------------------------------------------------------------
    type   = "Stop"
    side   =  "Sell"
    amount = size
    price  = priceTrig
    params = {
        'posSide': 'Short',
        'takeProfit': {'triggerPrice': priceTrig_tp},
        'stopPrice': priceTrig,    
        'stopLoss': {'triggerPrice': priceTrig_sl}
    }
elif side == 'long':
    # 3.) the long------------------------------------------------------------------
    type   = "Stop"
    side   =  "Buy"
    amount = size
    price  = priceTrig
    params = {
        'posSide': 'Long',
        # 'takeProfit': {'triggerPrice': priceBuy_tp},
        'stopPrice': priceTrig,    
        'stopLoss': {'triggerPrice': priceTrig_sl}
    }
else:
    messages = messages + f'side error::{side}<BR>\n'

thisbuyStopSellStopResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)

written = fn_jsonResultsToFile('thisbuyStopSellStopResponse', thisbuyStopSellStopResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: ', written)

print(f"""
          thisSubAcct ::{thisSubAcct}
          side        ::{side       }
          coin        ::{coin       }
          size        ::{size       }
          priceTrig   ::{priceTrig  }
          priceTrig_tp::{priceTrig_tp}
          priceTrig_sl::{priceTrig_sl}
      """
)
      
#endregion