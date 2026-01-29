# caller.py

# privateData.py
#     secret
# secret
# getCredentials

from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2] / 'gcf_pSAR'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fn_contractQty, fns_misc (fn_phemexSymbolFromTVsymbol)

_, key, secret = fn_getExchangeForThisSubAcct("gift")
print(f'{_}, {key}, {secret} ')
# print(f'{key}, {secret} ')