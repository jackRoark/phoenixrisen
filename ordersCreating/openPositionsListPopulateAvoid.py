#region: comments, imports
# get open positions
#     add them to avoid
#     format list for tradingview watchlist
# from openPositionsList.py and preferedAvoid.py 
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import * # fn_positionAlreadyOpen
from fns_misc import fn_phemexSymbolFromTVsymbol
from google.cloud import firestore
db = firestore.Client()
#endregion

avoid_ref = db.collection('preferedAvoid').document('avoid')

avoidCoins_before = avoid_ref.get().to_dict().get('coins_avoid') # , ['error_empty']

list_openPositions = fn_positionAlreadyOpen('all', 'sechs') 
# list_openPositions = ['MYROUSDT', 'STEEMUSDT', 'MANAUSDT', 'STRKUSDT', 'TIAUSDT', 'SANDUSDT', 'COTIUSDT', 'LUNA2USDT', 'POWRUSDT', 'BOMEUSDT', 'ROSEUSDT', 'ETHWUSDT', 'ZKUSDT', 'STORJUSDT', 'RSRUSDT', 'RVNUSDT', 'RONUSDT', 'GLMUSDT', 'POLYXUSDT', 'PENDLEUSDT', 'ARBUSDT']
if list_openPositions:
    avoid_ref.set({'coins_avoid': firestore.ArrayUnion(list_openPositions)}, merge=True)
avoidCoins_now = avoid_ref.get().to_dict().get('coins_avoid') # or {}

print("\nvvvvvvv*** 'preferedAvoid/avoid/coins_avoid' ***vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
print(f'\navoid before::[{len(avoidCoins_before)}] {avoidCoins_before}')
print(f'\namount live to add::[{len(list_openPositions)}]')
print(f'\navoid now::[{len(avoidCoins_now)}]  avoidCoins_now {avoidCoins_now}')
print(f'\n-------***for tradingview watchlist***--[{len(list_openPositions)}]-----------------------------------------------')
# commas, prefix, sufix, omit u
print(", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in list_openPositions))
print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")
