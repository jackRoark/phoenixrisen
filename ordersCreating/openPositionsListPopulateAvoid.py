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
# list_openPositions = ['ETHFIUSDT', 'OGNUSDT', 'C98USDT', 'FLMUSDT', 'LUNA2USDT', 'RLCUSDT', 'HOOKUSDT', 'ALTUSDT', 'MANTAUSDT', 'STXUSDT', 'AIUSDT', 'SLERFUSDT', 'TRUUSDT', 'IDUSDT', 'ARKMUSDT', 'WLDUSDT', 'PENDLEUSDT', 'ONDOUSDT', 'ZETAUSDT', 'ARUSDT', 'ADAUSDT', 'POLYXUSDT', 'AGLDUSDT', 'GTCUSDT', 
# 'BATUSDT', 'UMAUSDT', 'BIGTIMEUSDT', 'IMXUSDT', 'TAOUSDT', 'PYTHUSDT', 'MEWUSDT', 'GRTUSDT', 'CETUSUSDT', 'GMTUSDT', 'STRKUSDT', 'LUNCUSDT']

avoid_ref.set({'coins_avoid': firestore.ArrayUnion(list_openPositions)}, merge=True)
avoidCoins_now = avoid_ref.get().to_dict().get('coins_avoid') # or {}

print("\n-------*** 'preferedAvoid/avoid/coins_avoid' ***-----------------------------------------")
print("avoid before:", avoidCoins_before)
print()
print("avoid now:", avoidCoins_now)
print("\n-------***for tradingview watchlist***----------------------------------------------------")
# commas, prefix, sufix, omit u
print(", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in list_openPositions))
print("--------------------------------------------------------------------------------------------")
