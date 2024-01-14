import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[3] / 'ordersCreating/gcf_aroonHTFs')) # for fn_getExchangeForThisSubAcct in fns_ccxt
from fns_ccxt import *