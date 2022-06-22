import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
# sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from fns_misc import *
# from myFunctions import *

# |||||||||||||||||||||||||||||||||||||||||||||||||||||
thisCoin = 'BTCUSDPERP'
thisSymbol = fn_phemexSymbolFromTVsymbol(thisCoin)
print('thisSymbol: ', thisSymbol)

thisMdict = fn_intialAndMaintMargin(thisSymbol)
print(type(thisMdict))
print('maintenanceMargin: ', thisMdict['maintenanceMargin'])

print('maintenanceMargin: ', thisMdict.get('maintenanceMargin'))


thisContractSize = fn_contractSize('uBTCUSD')
print("thisContractSize:  ", thisContractSize)