# functions that query ccxt
# # first one from openOrdersPositions.py

# from ccxt_kit import exchange
# above didn't work on gcf
# import sys
# # the directory to import from (same dir)-->but why?
# sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/')
# from gcf_mothersDay import config  
import ccxt
import config
    # sub-account eins
global exchange
exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap',
        'enableRateLimit': True,
        'verbose': True
    }
})
markets = exchange.load_markets()

from fns_misc import fn_intialAndMaintMargin, fn_contractSize, fn_phemexSymbolFromTVsymbol
import math

# apparently phemex doesn't have accountPosition (no 's') for ccxt to make a
# fetch_position with, so do list way
def fn_positionAlreadyOpen(phemexSymbol):
    params = {'settle': 'USDT'}
    positions = exchange.fetch_positions(params=params)
    print('positions:::', positions, ':::')
    openPositions_list = []
    for position in positions:
        if position.get("contracts") > 0:
            openPositions_list.append(position['info'].get("symbol"))    
    # print('openPositions_list:::', openPositions_list)
    if phemexSymbol in openPositions_list:
        return True
    else:
        return False
phemSymbol = fn_phemexSymbolFromTVsymbol('GALAUSDT.P')
# print(phemSymbol)
print('fn_positionAlreadyOpen(phemSymbol):::', fn_positionAlreadyOpen(phemSymbol))

# number of contracts calculated for 3% of account (from scratch_fn_contractQty)
def fn_contractQty(symbol_phemex, tv_close, percentOfAccount=0.03):
    params  = {"code":"USDT"}
    balance = exchange.fetchBalance(params)
    balanceFree  = balance['USDT'].get('free')
    # print('balanceFree', balanceFree)
    maxLeverage = fn_intialAndMaintMargin(symbol_phemex).get('maxLeverage')
    contractSize_ = fn_contractSize(symbol_phemex)
    
    balance3p      = balanceFree * percentOfAccount
    leveragedPower = balance3p * maxLeverage
    contractCost   = contractSize_ * tv_close
    maxQtyBuyContracts_gross = leveragedPower / contractCost
    maxQtyBuyContracts   = math.floor(maxQtyBuyContracts_gross)

    return maxQtyBuyContracts

# print(fn_contractQty('DOTUSDT', 6.045))