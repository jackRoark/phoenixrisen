# create long list_toSend for testing placeOrderloop

import json
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc

str_newOnes = '''
PHEMEX:MANTAUSDT.P
PHEMEX:SNXUSDT.P
PHEMEX:EOSUSDT.P
PHEMEX:STEEMUSDT.P
PHEMEX:AAVEUSDT.P
PHEMEX:AXSUSDT.P
PHEMEX:LPTUSDT.P
PHEMEX:IOTXUSDT.P
PHEMEX:EGLDUSDT.P
PHEMEX:MYROUSDT.P
PHEMEX:BEAMUSDT.P
PHEMEX:ALTUSDT.P
PHEMEX:BLURUSDT.P
PHEMEX:RDNTUSDT.P
PHEMEX:MINAUSDT.P
PHEMEX:VETUSDT.P
PHEMEX:SUSHIUSDT.P
PHEMEX:PORTALUSDT.P
PHEMEX:ASTRUSDT.P
PHEMEX:PHBUSDT.P
PHEMEX:1000XECUSDT.P
PHEMEX:TOKENUSDT.P
PHEMEX:KASUSDT.P
PHEMEX:POWRUSDT.P
PHEMEX:ENSUSDT.P
PHEMEX:NFPUSDT.P
PHEMEX:COMPUSDT.P
PHEMEX:CRVUSDT.P
PHEMEX:SLERFUSDT.P
PHEMEX:LUNA2USDT.P
PHEMEX:COREUSDT.P
PHEMEX:ZECUSDT.P
PHEMEX:ANKRUSDT.P
PHEMEX:QNTUSDT.P
PHEMEX:AXLUSDT.P
PHEMEX:KNCUSDT.P
PHEMEX:XTZUSDT.P
PHEMEX:BALUSDT.P
PHEMEX:API3USDT.P
PHEMEX:COTIUSDT.P
PHEMEX:1INCHUSDT.P
PHEMEX:ONEUSDT.P
PHEMEX:ZRXUSDT.P
PHEMEX:ACEUSDT.P
PHEMEX:TRUUSDT.P
PHEMEX:CAKEUSDT.P
PHEMEX:ROSEUSDT.P
PHEMEX:ZILUSDT.P
PHEMEX:AIUSDT.P
PHEMEX:RLCUSDT.P
PHEMEX:DYMUSDT.P
PHEMEX:CHRUSDT.P
PHEMEX:TRXUSDT.P
PHEMEX:TUSDT.P
PHEMEX:XVGUSDT.P
PHEMEX:FLMUSDT.P
PHEMEX:SUPERUSDT.P
PHEMEX:CYBERUSDT.P
PHEMEX:BOMEUSDT.P
PHEMEX:BAKEUSDT.P
PHEMEX:ACHUSDT.P
PHEMEX:TLMUSDT.P
PHEMEX:NTRNUSDT.P
PHEMEX:HFTUSDT.P
PHEMEX:NMRUSDT.P
PHEMEX:RSRUSDT.P
PHEMEX:BANDUSDT.P
PHEMEX:WOOUSDT.P
PHEMEX:JOEUSDT.P
PHEMEX:QTUMUSDT.P
PHEMEX:YFIUSDT.P
PHEMEX:BELUSDT.P
PHEMEX:STORJUSDT.P
PHEMEX:AGLDUSDT.P
PHEMEX:XVSUSDT.P
PHEMEX:BIGTIMEUSDT.P
PHEMEX:IDUSDT.P
PHEMEX:DASHUSDT.P
PHEMEX:SPELLUSDT.P
PHEMEX:CTSIUSDT.P
PHEMEX:USTCUSDT.P
PHEMEX:CELOUSDT.P
PHEMEX:KAVAUSDT.P
PHEMEX:SXPUSDT.P
PHEMEX:SKLUSDT.P
PHEMEX:AUCTIONUSDT.P
PHEMEX:FLOWUSDT.P
PHEMEX:ZBCNUSDT.P
PHEMEX:ENJUSDT.P
PHEMEX:RVNUSDT.P
PHEMEX:UMAUSDT.P
PHEMEX:ICXUSDT.P
PHEMEX:LQTYUSDT.P
PHEMEX:LRCUSDT.P
PHEMEX:ZEUSUSDT.P
PHEMEX:MAGICUSDT.P
PHEMEX:MAVUSDT.P
PHEMEX:PERPUSDT.P
PHEMEX:FXSUSDT.P
PHEMEX:LINAUSDT.P
PHEMEX:GMXUSDT.P
PHEMEX:BADGERUSDT.P
PHEMEX:DENTUSDT.P
PHEMEX:STGUSDT.P
PHEMEX:ILVUSDT.P
PHEMEX:TWTUSDT.P
PHEMEX:BNTUSDT.P
PHEMEX:SFPUSDT.P
PHEMEX:NKNUSDT.P
PHEMEX:WAXPUSDT.P
PHEMEX:HOTUSDT.P
PHEMEX:GTCUSDT.P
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
        "thisTimeBarClose": "2025.04.21 12:07:00",
        "ticker": ticker,
        "side": "long"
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
print('counter', counter-1)