import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_ccxt import *
from fns_misc import *


thisSymbol = 'AXS'

thisSymbol = fn_phemexSymbolFromTVsymbol(thisSymbol)
print(thisSymbol)


posistionIsOpen = fn_positionAlreadyOpen(thisSymbol)

print(posistionIsOpen)