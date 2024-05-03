# D:\_\gitRepos\phoenixRisen>"D:\_\gitRepos\phoenixRisen\venvs\venv_functions-framework\Scripts\python.exe" ordersCreating\gcf_aroonHTFs_forLocal\scratch_subAccts_openPositionsThisSymbol.py (just ONE way of doing it)

from pathlib import Path
import sys
# sys.path.append(str(Path(__file__).resolve().parents[2] / 'gcf_aroonHTFs')) #sql includes
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import *

symbol = fn_phemexSymbolFromTVsymbol('btc')

tuples_tpSlSubaccts =[
    # (10, 1.5, 'eins' ),
    # (10, 2  , 'zwei' ),
    # (10, 3  , 'drei' ),
    # (5 , 1.5, 'fier' ),
    # (5 , 2  , 'five' ),
    # (5 , 3  , 'sechs'),
    (5 , 3  , 'sieben')
    ]

# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ PLACE ORDER LOOP $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
for tup in tuples_tpSlSubaccts:
    # print(f'tp::{tup[0]} sl::{tup[1]} sub-acct::{tup[2]}')
    thisTP      = tup[0]
    thisSL      = tup[1]
    thisSubAcct = tup[2]

    b_positionAlreadyOpen = fn_positionAlreadyOpen(symbol, thisSubAcct) 
    print(f'{thisSubAcct}_{thisTP}_{thisSL}:::{b_positionAlreadyOpen}_{symbol}')
