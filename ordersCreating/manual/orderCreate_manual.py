from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fns_misc
from datetime import datetime as dt, timezone

# main.py at 
# https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--aroonHTFs_v2
# is expecting these:

{ 
    "ticker"            : "CFXUSDT.P", 
    "thisTimeBarClose"  : "2024.01.23 19:00:00", 
    "close"             : "0.1738", 
    "stratName"         : "__S1__S2__S3__S4", 
    "atr"               : "0.0014909502"}
 
coin            = 'grt'
side            = 'long'
# side            = 'short' # on/off
symbolPhemex    = fn_phemexSymbolFromTVsymbol(coin)
utcNow_tvFormat = dt.now(timezone.utc).strftime('%Y.%m.%d %H:%M:%S')
float_close     = fn_markPrice(symbolPhemex).get('markPrice')
stratName       = 'manual_B' if side == 'long' else 'manual_S'
float_atr       = 0.7432
json_orderRequestDetails = {
    "ticker"          : symbolPhemex, 
    "thisTimeBarClose": utcNow_tvFormat, 
    "close"           : float_close, 
    "stratName"       : stratName, 
    "atr"             : float_atr
}
print(json_orderRequestDetails)