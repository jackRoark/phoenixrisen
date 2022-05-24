
from fns_ccxt import *
symbol = "xxx" + "/USD:USD"
fn_isPositionAlreadyOpen(symbol)

if fn_isPositionAlreadyOpen(symbol):
    print("yes")
else:
    print("no")