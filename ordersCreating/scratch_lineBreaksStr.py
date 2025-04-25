import json
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc

str_newOnes = '''
PHEMEX:1000SHIBUSDT.P
PHEMEX:SUIUSDT.P
PHEMEX:ARBUSDT.P
PHEMEX:ETCUSDT.P
PHEMEX:POLUSDT.P
PHEMEX:NEARUSDT.P
PHEMEX:WUSDT.P
PHEMEX:HIGHUSDT.P
PHEMEX:LINKUSDT.P
PHEMEX:GLMUSDT.P
PHEMEX:ATAUSDT.P
PHEMEX:ONGUSDT.P
PHEMEX:1000FLOKIUSDT.P
PHEMEX:ARKMUSDT.P
PHEMEX:WIFUSDT.P
PHEMEX:LTCUSDT.P
PHEMEX:POPCATUSDT.P
PHEMEX:BCHUSDT.P
PHEMEX:MKRUSDT.P
PHEMEX:PENDLEUSDT.P
PHEMEX:HBARUSDT.P
PHEMEX:ONDOUSDT.P
PHEMEX:AVAXUSDT.P
PHEMEX:LEVERUSDT.P
PHEMEX:HIFIUSDT.P
PHEMEX:ENAUSDT.P
PHEMEX:TRBUSDT.P
PHEMEX:GALAUSDT.P
PHEMEX:ZETAUSDT.P
PHEMEX:FETUSDT.P
PHEMEX:NEOUSDT.P
PHEMEX:ARUSDT.P
PHEMEX:SEIUSDT.P
PHEMEX:STXUSDT.P
PHEMEX:DOTUSDT.P
'''

# Split the string by line breaks and filter out empty lines
lines = [line.strip() for line in str_newOnes.split('\n') if line.strip()]

json_orders = []

counter = 1
for line in lines:
    # # Extract the part after 'PHEMEX:' and before 'USDT.P'
    # coin_part = line.split(':')[1].split('USDT.P')[0]
    # Extract the part after 'PHEMEX:' and before '.P'
    ticker = line.split(':')[1].split('.')[0]
    
    # # Remove '1000' prefix if present (for cases like 1000PEPE)
    # ticker = coin_part.lower().replace('1000', '')
    
    order = {
        "thisTimeBarClose": "2025.04.21 12:01:00",
        "ticker": ticker,
        "side": "short"
    }
    json_orders.append(order)
    
    # symbol_phemex = fn_phemexSymbolFromTVsymbol(coin_part)
    # try:
    #     print(f'counter::{counter}, line::{line}, markfn_markPrice::{fn_markPrice(symbol_phemex)}')
    # except Exception as e:
    #     print(f'Exception::{e}'               )
    #     print(f'counter::{counter}, line::{line}, type::::;;:{type(e).__name__}')
    counter += 1
        
# Pretty print the result
print(json.dumps(json_orders, indent=4))
print()
print(json_orders)
print(counter-1)