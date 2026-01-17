DEP
#region: foo
################################################  
# enter sub-acct, side, coin, size, priceTrig
################################################  
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
# sys.path.append(str(Path(__file__).resolve().parents[1] / 'gcf_placeOrderLoop'))
# it's pulling from aroon
# see https://chat.deepseek.com/a/chat/s/1de4cfdc-a2c9-4162-b15e-9620bf4a51f6
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
#endregion  
thisSubAcct   = 'neun' #|||||||||||||||||||||||||||||||||||||||||||||||||||||||||
side          = 'short' # short long #|||||||||||||||||||||||||||||||||||||||||||
coin          = 's' #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
size          = 183 * 2 # fn_positionAlreadyOpen(symbol_phemex, thisSubAcct, return_contracts=True) * 10
priceTrig     = 0.5475 #|||||||||||||||||||||||||||||||||||||||||||||||||||||||||
priceTrig_tp  = 0.5448 #|||||||||||||||||||||||||||||||||||||||||||||||||||||||||
priceTrig_sl  = 0.5626 #|||||||||||||||||||||||||||||||||||||||||||||||||||||||||
# exchange       = fn_getExchangeForThisSubAcct(thisSubAcct)
messages       = 'prefix' 
# symbol_phemex  = fn_phemexSymbolFromTVsymbol(coin)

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
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'gcf_placeOrderLoop'))
from fns_ccxt import *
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