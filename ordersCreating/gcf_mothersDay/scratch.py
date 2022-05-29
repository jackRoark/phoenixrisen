
from fns_ccxt import *
symbol = "xxx" + "/USD:USD"
fn_positionAlreadyOpen(symbol)

if fn_positionAlreadyOpen(symbol):
    print("yes")
else:
    print("no")