
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import * 

list_openPositions = fn_positionAlreadyOpen('all', 'sieben') # ||||||||||||||||||||||||
# list_openPositions = ['ONDOUSDT', 'XRPUSDT', 'DOTUSDT', 'LINKUSDT', 'JTOUSDT', 'ADAUSDT', 'KASUSDT', 'RSRUSDT', 'BTCUSDT', 'LDOUSDT', 'SNXUSDT', 'SUIUSDT', 'RUNEUSDT', 
# 'ETHUSDT', 'ENAUSDT', 'POLUSDT', 'BCHUSDT', 'ALGOUSDT', 'CETUSUSDT', 'XLMUSDT', 'TAOUSDT', 'ICPUSDT', 'BADGERUSDT']

print(f'\n-------***added to preferedAvoid/avoid/coins_avoid ***------------------------------------')
print(list_openPositions)
print(f'\n-------***for tradingview watchlist***-----[{len(list_openPositions)}]--------------------------------------------')
# commas, prefix, sufix, omit u
print(", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in list_openPositions))
print("--------------------------------------------------------------------------------------------")


# new = ['KASUSDT', 'IOTXUSDT', 'LDOUSDT', 'ALGOUSDT', 'SNXUSDT', 'LINKUSDT', 'SUIUSDT', 'BCHUSDT', 'AVAXUSDT', 'XRPUSDT', 'ENAUSDT', 'ETHUSDT', 'DOTUSDT', 'POLUSDT', 'NEARUSDT', 'BTCUSDT', 'FILUSDT', 'RUNEUSDT', 'SOLUSDT', 'FETUSDT', 'HBARUSDT', 'ONDOUSDT', 'DOGEUSDT', 'ADAUSDT', 'u1000PEPEUSDT', 'TIAUSDT', 'XLMUSDT', 'ICPUSDT', 'CETUSUSDT', 'TAOUSDT', 'BADGERUSDT']
# print(f'new::[{len(new)}] {new}')
# truly_new = [coin for coin in new if coin not in list_openPositions]
# 
# print(f'truly_new::[{len(truly_new)}] {truly_new}')


# Continuing wiht the example prices, if I decide to set the take-profit at $59,950 (below the current price of $60,000 but above your entry of $58,000 for profit), with "Post-Only", does the price have to be between the current price and the best bid? 
 
# get coins in avoid not in this list (these were rejected in main.py)
