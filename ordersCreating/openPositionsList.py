
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import * 

# list_openPositions = fn_positionAlreadyOpen('all', 'sechs')
list_openPositions = ['ETHFIUSDT', 'OGNUSDT', 'C98USDT', 'FLMUSDT', 'LUNA2USDT', 'RLCUSDT', 'HOOKUSDT', 'ALTUSDT', 'MANTAUSDT', 'STXUSDT', 'AIUSDT', 'SLERFUSDT', 'TRUUSDT', 'IDUSDT', 'ARKMUSDT', 'WLDUSDT', 'PENDLEUSDT', 'ONDOUSDT', 'ZETAUSDT', 'ARUSDT', 'ADAUSDT', 'POLYXUSDT', 'AGLDUSDT', 'GTCUSDT', 
'BATUSDT', 'UMAUSDT', 'BIGTIMEUSDT', 'IMXUSDT', 'TAOUSDT', 'PYTHUSDT', 'MEWUSDT', 'GRTUSDT', 'CETUSUSDT', 'GMTUSDT', 'STRKUSDT', 'LUNCUSDT']

print("\n-------***added to preferedAvoid/avoid/coins_avoid ***------------------------------------")
print(list_openPositions)
print("\n-------***for tradingview watchlist***----------------------------------------------------")
# commas, prefix, sufix, omit u
print(", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in list_openPositions))
print("--------------------------------------------------------------------------------------------")


new = ['VETUSDT', 'NTRNUSDT', 'RSRUSDT', 'RLCUSDT', 'u10000LADYSUSDT', 'JUPUSDT', 'TRBUSDT', 'DOTUSDT', 'TRUUSDT', 'BAKEUSDT', 'POPCATUSDT', 'EDUUSDT', 'ALPACAUSDT', 'TONUSDT', 'ALICEUSDT', 'QTUMUSDT', 'SPELLUSDT', 'AGLDUSDT', 'HOTUSDT', 'THETAUSDT', 'STRKUSDT', 'GMTUSDT']

truly_new = [coin for coin in new if coin not in list_openPositions]

print(truly_new)


# Continuing wiht the example prices, if I decide to set the take-profit at $59,950 (below the current price of $60,000 but above your entry of $58,000 for profit), with "Post-Only", does the price have to be between the current price and the best bid? 
 
# get coins in avoid not in this list (these were rejected in main.py)