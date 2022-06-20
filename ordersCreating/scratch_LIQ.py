import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import *
import json


coin             = 'LINK' #|||||||||||||||||
symbol           = fn_phemexSymbolFromTVsymbol(coin)
contractSize     = fn_contractSize(coin)                  

contracts        = 1     #|||||||||||||||||
entry            = 6.545 #|||||||||||||||||
value            = contractSize * entry
leverage         = 3    #|||||||||||||||||

str_dict_margins = fn_intialAndMaintMargin(symbol)
dict_margins     = json.loads(str_dict_margins)
initialMargin    = float(dict_margins.get('initialMargin').replace("%",""))     /100 
maintMargin      = float(dict_margins.get('maintenanceMargin').replace("%","")) /100

print(
f'coin            {coin}\n'
f'symbol          {symbol}\n'
f'contractSize    {contractSize}\n'
f'contracts       {contracts}\n'
f'entry           {entry}\n'
f'value           {value}\n'
f'leverage        {leverage}\n'
f'str_dict_margins{dict_margins}\n'
f'initialMargin   {initialMargin}\n'
f'maintMargin     {maintMargin}\n'
    )

# phemex long
# Liquidation Value = Open Value – Open Value x Maintenance Margin + (Open Value/Leverage)
# Liquidation Value = Open Value + Open Value x Maintenance Margin – (Open Value/Leverage)
liqValue            = value      + value      * maintMargin        - (value     /leverage)
# Liquidation Price = Liquidation Value/(Contract Quantity x Contract Size)
liqPrice          = liqValue         /(contracts         * contractSize )

# # phemex short
# Liquidation Value = Open Value – Maintenance Margin + Initial Margin
# Liquidation Value = Open Value – Open Value x Maintenance Margin + (Open Value/Leverage)
# Liquidation Price = Liquidation Value/(Contract Quantity x Contract Size)


# # bybit
# Liquidation Price =  Entry Price * (1 - Initial Margin Rate + Maintenance Margin Rate) - Extra Margin Added/ Contract Size
liqPrice_bybit      =  entry       * ((1 - initialMargin      + maintMargin            ) - 0                )/1# contractSize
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

# newLev = (-liqPrice/((contracts*contractSize)*value)) + 1 - maintMargin--->wrong algebra!
newLev = 1 / (1 + maintMargin -( (newLIQ * (contracts*contractSize)) / value ) )
print("newLev: ", newLev)

# now see if newLev gives newLIQ

liqValue          = value      + value      * maintMargin        - (value     /newLev)
# Liquidation Price = Liquidation Value/(Contract Quantity x Contract Size)
liqPrice          = liqValue         /(contracts         * contractSize )
newLIQ = liqPrice
print("newLIQ gotten from newLev", newLIQ)