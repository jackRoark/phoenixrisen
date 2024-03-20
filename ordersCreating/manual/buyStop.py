# works on venv_closedPNL or C:/Users/newye/AppData/Local/Programs/Python/Python39/python.exe

# was going to call this orderCreate_manual_LOCAL.py but am going to have several
# so I shortened it
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc


# ********************************************************
thisSubAcct = 'sieben'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
# ********************************************************    

paramsUSDT = {"code":"USDT"}
balanceUSDT = exchange.fetchBalance(paramsUSDT)
balanceFree_USDT = balanceUSDT['USDT'].get('free')
print('balanceFree_USDT::', balanceFree_USDT)