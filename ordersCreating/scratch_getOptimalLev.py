# from scratch_LIQ.py;  onenote:liq in the flow
# given the entry and sl, get the optimal leverage, which should be just outside of
# the sl. this was for testing fn_optimalLeverage to see old/new liq/lev for past 
# errors: 
#   11049,\"msg\":\"TE_BUY_SL_SHOULD_GT_LIQ
#   11051,\"msg\":\"TE_SELL_SL_SHOULD_LT_LIQ and 

import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
import json
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *
from fns_misc import *
import math
# |||||||||||||||||||||||||||||||||||||||
thisSignal            = "ZEC_220620-1840"
thisManyDecimalPlaces = 4

signals = db.collection("signals").document(thisSignal) \
    .get()
signal_dict = signals.to_dict()


# given:
tv_ticker = signal_dict.get('ticker')
m_sr      = signal_dict.get("m_sr")
entry     = float(signal_dict.get('close'))
if m_sr == 'passedLong-sr':
    sl = float(signal_dict.get('bandLower'))
    shouldbe = "('pposed to be <= 0.995)"
else:
    sl = float(signal_dict.get('bandUpper'))
    shouldbe = "('pposed to be >= 1.005)"

symbolPhemex  = fn_phemexSymbolFromTVsymbol(tv_ticker)

dict_optimalLev = fn_optimalLeverage(symbolPhemex, entry, sl)
newLev          =            dict_optimalLev.get("newLev")
newLevFloor     = math.floor(dict_optimalLev.get('newLev'))

oldLIQ          = dict_optimalLev.get('oldLIQ')
newLIQ          = dict_optimalLev.get("newLIQ")
optimalLev      = dict_optimalLev.get("optimalLev")

print(
f'thisSignal     : {thisSignal}\n'
f'm_sr           : {m_sr}\n'
f'tv_ticker      : {tv_ticker}\n'
f' \n'
f'entry          : {fn_decimalize(entry,  thisManyDecimalPlaces)}\n'
f'sl             : {fn_decimalize(sl,     thisManyDecimalPlaces)}\n'
f'oldLIQ         : {fn_decimalize(oldLIQ, thisManyDecimalPlaces)}\n'
f'oldLIQ % of SL : {fn_decimalize(oldLIQ/sl, 4)} {shouldbe}\n'
f' \n'
f'optimalLev     : {optimalLev}\n'
f'newLiq         : {fn_decimalize(newLIQ, thisManyDecimalPlaces)}\n'
f'newLIQ % of SL : {fn_decimalize(newLIQ/sl, 4)}\n'
f'newLev         : {newLev}\n'
f'newLevFloor    : {newLevFloor}\n'
f'{dict_optimalLev}'
    )





# # phemex short```````````````````````````````````````````````````````````````````````
# Liquidation Value = Open Value – Maintenance Margin + Initial Margin
# # above is for CROSS! ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# Liquidation Value = Open Value – Open Value x Maintenance Margin + (Open Value/Leverage)
# Liquidation Price = Liquidation Value/(Contract Quantity x Contract Size)



# # phemex short```````````````````````````````````````````````````````````````````````
# LiqVal =  Value –  Value x maintMargin + ( Value/Lev)
# LiqVal =  Value * ( 1   -  maintMargin + ( 1/Lev))



# LiqPRICE =  (Value * ( 1   -  maintMargin + ( 1/Lev)))/(contractQty * contractSize)

# LiqPRICE*(contractQty * contractSize) =  Value * ( 1 - maintMargin + ( 1/Lev))

# (LiqPRICE*(contractQty * contractSize))/Value =   1 - maintMargin + ( 1/Lev)

# ((LiqPRICE*(contractQty * contractSize))/Value) -1 + maintMargin =   ( 1/Lev)

# 1/(((LiqPRICE*(contractQty * contractSize))/Value) -1 + maintMargin )=   Lev
# or
# Lev = 1/(((LiqPRICE*(contractQty * contractSize))/Value) -1 + maintMargin )
# or
# Lev = 1/( -1 + maintMargin + ((LiqPRICE*(contractQty * contractSize))/Value) )



