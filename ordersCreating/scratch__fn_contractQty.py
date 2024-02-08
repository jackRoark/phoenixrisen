# from balance.py, scratch_getContractSize.py
# eventually, code traveled through:
# balance.py, scratch_getContractSize.py, scratch__fn_contractQty.py, 
#     fns_misc.py/fn_contractQty
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from ccxt_kit import exchange
from fns_misc import fn_phemexSymbolFromTVsymbol, fn_intialAndMaintMargin, fn_contractSize
import datetime
import math
# from gcf_mothersDay import fns_misc_kit

# import sys
# sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
# from fns_misc import *
# ======================================================================= symbol
# coming from json from webhook
symbol_tradingView = 'DOTUSDT.P'
# coin = symbol_tradingView.replace("USDPERP", "")
# symbol_ccxt   = coin.upper() + "/USD:USD"
symbol_phemex = fn_phemexSymbolFromTVsymbol(symbol_tradingView)
# ====================================================================== balance
params  = {"code":"USD"}
balance = exchange.fetchBalance(params)
balanceFree  = balance['USD'].get('free')
balanceUsed  = balance['USD'].get('used')
balanceTotal = balance['USD'].get('total')
# ======================================================================= ticker
# can use either ccxt sympol or phemex symbol at ccxt?->yes
thisTicker = exchange.fetchTicker(symbol_phemex)    
ask = thisTicker.get('ask')
high    = thisTicker.get("high")
low     = thisTicker.get("low")
open    = thisTicker.get("open")
close   = thisTicker.get("close")
bid     = thisTicker.get("bid")
ask     = thisTicker.get("ask")
vwap    = thisTicker.get("vwap")
last    = thisTicker.get("last")
average = thisTicker.get("average")
# ================================================================== maxLeverage
maxLeverage = fn_intialAndMaintMargin(symbol_phemex).get('maxLeverage')
# ================================================================= contractSize
contractSize = fn_contractSize(symbol_phemex)

timeStart = datetime.datetime.utcnow()

print(
    f'symbol_phemex::: {symbol_phemex }\n'
    f'free::::::::::::$ {balanceFree}\n'
    f'used          : {balanceUsed }\n'
    f'total         : {balanceTotal}\n'
    f'high   ::: {high   }\n'    
    f'low    ::: {low    }\n'    
    f'open   ::: {open   }\n'    
    f'close  ::: {close  }\n'      
    f'bid    ::: {bid    }\n'  
    f'ask:::::::::::::$ {ask    }\n'  
    f'vwap   ::: {vwap   }\n'    
    f'last   ::: {last   }\n'    
    f'average::: {average}\n'      
    f'maxLeverage::::{maxLeverage}\n'  
    f'contractSize:::{contractSize}\n'              
)
# get raw 3% balance 
balance3p      = balanceFree * .03
# power up with leverage
leveragedPower = balance3p * maxLeverage
# cost of one OM
# contractCost   = contractSize * ask
contractCost   = contractSize * last
# fee to add
takerFee       = contractCost * 0.0006
# cost of one OM with fee
contractCost_wFee = contractCost + takerFee
# max number of contracts I can buy with my power 
maxQtyBuyContracts_gross   = leveragedPower / contractCost_wFee
maxQtyBuyContracts_grossNF = leveragedPower / contractCost
# can only buy whole number 
maxQtyBuyContracts   = math.floor(maxQtyBuyContracts_gross)
maxQtyBuyContractsNF = math.floor(maxQtyBuyContracts_grossNF)
# cost of order buying max full contracts 
orderCost   = maxQtyBuyContracts   * contractCost
orderCostNF = maxQtyBuyContractsNF * contractCost
# initial margin
initialMargin = fn_intialAndMaintMargin(symbol_phemex).get('initialMargin')
# actual amount that's supposed to be slightly less than the 3%, but anyway
# adding the fee * 2 + initialMargin to estimate other fees as per formula see
# onenote:...attempt to match cost on console aborted
myFinalCost    = (orderCostNF/maxLeverage) + (maxQtyBuyContractsNF * takerFee * 2 + initialMargin)
# finalCost is what percent of the balance
actualPinteadOf3p = (myFinalCost / balanceFree)


print(
        f'3% of balance     = ${balance3p}\n'
        f'leveragedPower    = ${leveragedPower}\n'
        # f'contract cost     = ${contractSize*ask}\n'
        f'contract cost     = ${contractSize*last}\n'
        f'takerFee%/100     =  {takerFee}\n'
        f'contractCost_wFee = ${contractCost_wFee}\n'
        f'maxQtyBuyContracts_gross = {maxQtyBuyContracts_gross}\n'
        f'maxQtyBuyContracts       = {maxQtyBuyContracts}\n'
        f'orderCost   =  ${orderCost}\n'
        f'maxQtyBuyContracts_grossNF = {maxQtyBuyContracts_grossNF}\n'
        f'maxQtyBuyContractsNF       = {maxQtyBuyContractsNF}\n'
        f'orderCostNF   =  ${orderCostNF}\n'
        f'myFinalCost =  ${myFinalCost}\n'
        f'initialMargin = {initialMargin}\n'
        f'actualPinteadOf3p = {actualPinteadOf3p}\n'
        )
'''
{{{subtract fee from leveragedPower}}}
or add fee to contractCost?
'''
DEP
see ordersCreating\manual\orderCreate_manual.py instead



print("timeStart", timeStart)
print("time__End", datetime.datetime.utcnow())