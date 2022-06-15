import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from fns_misc import *
from myFunctions import *

# |||||||||||||||||||||||||||||||||||||||||||||||||||||
thisCoin = 'yfi'
thisSymbol = fn_phemexSymbolFromTVsymbol(thisCoin)
print(thisSymbol)

thisMdict = fn_intialAndMaintMargin(thisSymbol)
print(thisMdict)
