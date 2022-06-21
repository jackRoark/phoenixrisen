import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import *
import json


coin             = 'LINK' #|||||||||||||||||
symbol           = fn_phemexSymbolFromTVsymbol(coin)
contractSize     = fn_contractSize(coin)                  

contractQty        = 1     #|||||||||||||||||
entry            = 6.545 #|||||||||||||||||
value            = contractSize * entry * contractQty
leverage         = 3    #|||||||||||||||||

dict_margins = fn_intialAndMaintMargin(symbol)
initialMargin    = dict_margins.get('initialMargin')
maintMargin      = dict_margins.get('maintenanceMargin')

print(
f'coin            {coin}\n'
f'symbol          {symbol}\n'
f'contractSize    {contractSize}\n'
f'contractQty       {contractQty}\n'
f'entry           {entry}\n'
f'value           {value}\n'
f'leverage        {leverage}\n'
f'str_dict_margins{dict_margins}\n'
f'initialMargin   {initialMargin}\n'
f'maintMargin     {maintMargin}\n'
    )

# phemex long````````````````````````````````````````````````````````````````````````
# Liquidation Value = Open Value + Maintenance Margin – Initial Margin
# IS ABOVE EVEN RIGHT?!?-->yes, that's for CROSS
# Liquidation Value = Open Value + Open Value x Maintenance Margin – (Open Value/Leverage)
liqValue            = value      + value      * maintMargin        - (value     /leverage)
# Liquidation Price = Liquidation Value/(Contract Quantity x Contract Size)
liqPrice          = liqValue         /(contractQty         * contractSize )

# phemex short```````````````````````````````````````````````````````````````````````
Liquidation Value = Open Value – Maintenance Margin + Initial Margin
Liquidation Value = Open Value – Open Value x Maintenance Margin + (Open Value/Leverage)
Liquidation Price = Liquidation Value/(Contract Quantity x Contract Size)


# # bybit
# Liquidation Price =  Entry Price * (1 - Initial Margin Rate + Maintenance Margin Rate) - Extra Margin Added/ Contract Size
# liqPrice_bybit      =  entry       * ((1 - initialMargin      + maintMargin            ) - 0                )/1# contractSize
# not understanding the last part above. it's ok to ingore on some but others no


# print(liqValue)
print("liqPrice_phemex: ", liqPrice)
# print("liqPrice_bybit: ", liqPrice_bybit)

# long~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# so calculate LIQ before creating order. 
# if LIQ reachable before SL, create newSL-->no!, get new leverage to bring LIQ
# under SL
originalSL = 3.5
print("originalSL: ", originalSL)

if liqPrice > originalSL:
    # get newLeverage, which shoulb be under originalSL
    newLIQ = originalSL * 0.99

    # now get newLeverage needed to get newLIQ


print("newLIQ_needed: ", newLIQ)

# newLev = (-liqPrice/((contractQty*contractSize)*value)) + 1 - maintMargin--->wrong algebra!
newLev = 1 / (1 + maintMargin -( (newLIQ * (contractQty*contractSize)) / value ) )
print("newLev: ", newLev)

# now see if newLev gives newLIQ

liqValue          = value      + value      * maintMargin        - (value     /newLev)
# Liquidation Price = Liquidation Value/(Contract Quantity x Contract Size)
liqPrice          = liqValue         /(contractQty         * contractSize )
newLIQ = liqPrice
print("newLIQ gotten from newLev", newLIQ)

# next see onenote:liq in the flow; fns_misc; scratch_getOptimalLev.py