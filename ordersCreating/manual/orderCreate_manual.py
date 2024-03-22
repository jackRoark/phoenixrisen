# this is manual to gcf
# for manual to local, see orderCreate_manual_LOCAL.py --> correction: buyStop.py


# works on venv_closedPNL or C:/Users/newye/AppData/Local/Programs/Python/Python39/python.exe
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fns_misc
from datetime import datetime as dt, timezone
import json
import requests
url_main = 'https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--aroonHTFs_v2'

# main.py at 
# https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--aroonHTFs_v2
# is expecting these:
{ 
    "ticker"            : "CFXUSDT.P", 
    "thisTimeBarClose"  : "2024.01.23 19:00:00", 
    "close"             : "0.1738", 
    "stratName"         : "__S1__S2__S3__S4", 
    "atr"               : "0.0014909502"}
coin            = 'ssv'                               #|||||||
side            = 'long'
# side            = 'short' # on for short/off for long  #|||||||
symbolPhemex    = fn_phemexSymbolFromTVsymbol(coin)
json_atrClose   = fn_atrClose(coin)
utcNow_tvFormat = dt.fromtimestamp(json_atrClose['timestamp'], tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S')
float_atr       = round(json_atrClose['atr'], 6)
float_close     = json_atrClose['close']
stratName       = 'manual_B' if side == 'long' else 'manual_S'
dict_orderRequestDetails = {
    "ticker"          : symbolPhemex, 
    "thisTimeBarClose": utcNow_tvFormat, 
    "close"           : float_close, 
    "stratName"       : stratName, 
    "atr"             : float_atr
}
jsonStr_orderRequestDetails = json.dumps(dict_orderRequestDetails)
print(jsonStr_orderRequestDetails)

orderRequestResponse = requests.post(url_main, json=dict_orderRequestDetails)
print(orderRequestResponse)