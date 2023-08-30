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

from fns_misc import fn_intialAndMaintMargin, fn_contractSize, fn_phemexSymbolFromTVsymbol
import math

# apparently phemex doesn't have accountPosition (no 's') for ccxt to make a
# fetch_position with, so do list way
def fn_positionAlreadyOpen(phemexSymbol):
    params = {'settle': 'USDT'}
    positions = exchange.fetch_positions(params=params)
    openPositions_list = []
    for position in positions:
        if position.get("contracts") > 0:
            openPositions_list.append(position['info'].get("symbol"))    
    # print(openPositions_list)
    if phemexSymbol in openPositions_list:
        return True
    else:
        return False
# phemSymbol = fn_phemexSymbolFromTVsymbol('EGLDUSDT.P')
# print(phemSymbol)
# print(fn_positionAlreadyOpen(phemSymbol))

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

# testing subAcct selection=====================================================
apiKey_eins = '6ffb8dea-4c57-43f4-9f62-e22279f0c465'
secret_eins = 'EcSG4rQzYqMEipxBggRxoZMlLmFglWS_0SZUxGszv6RjYzk4ZTFjNS0wZjc0LTRlMWUtOGEyZS1jOGI5ZjIyYTc4YWE'
apiKey_zwei = 'e1dad321-e8c5-4acd-8d55-dce40bf789d5'
secret_zwei = 'iNYTkYGUn-h9h-SXpPdudZZKt6Xw8EO7TomK5GXI-mI2ODYyNDZjMC1hYmIxLTRlYTItYmFmMS00NThhNGFmYzE2ZGY'

def fn_getExchangeForThisSubAcct(subAcct):
    dict_subAccts = {
        'apiKey_eins' : '6ffb8dea-4c57-43f4-9f62-e22279f0c465',
        'secret_eins' : 'EcSG4rQzYqMEipxBggRxoZMlLmFglWS_0SZUxGszv6RjYzk4ZTFjNS0wZjc0LTRlMWUtOGEyZS1jOGI5ZjIyYTc4YWE',
        'apiKey_zwei' : 'e1dad321-e8c5-4acd-8d55-dce40bf789d5',
        'secret_zwei' : 'iNYTkYGUn-h9h-SXpPdudZZKt6Xw8EO7TomK5GXI-mI2ODYyNDZjMC1hYmIxLTRlYTItYmFmMS00NThhNGFmYzE2ZGY'
}
    thisApiKey = ('apiKey_' + subAcct) 
    thisSecret = ('secret_' + subAcct) 
    apiKey = dict_subAccts.get(thisApiKey) 
    secret = dict_subAccts.get(thisSecret) 
    exchange = ccxt.phemex({
        'apiKey': apiKey,
        'secret': secret,
        'options': {
            'defaultType': 'swap',
            'enableRateLimit': True,
            'verbose': True
        }
    })
    markets = exchange.load_markets()
    return exchange

# # don't need this for each functino anymore!
# # just call the first line just before calling exchange each time
# def fetchBalance_forThisSubAcct(coin='USDT', subAcct='eins'):
#     exchange = fn_getExchangeForThisSubAcct(subAcct)

#     params  = {"code": coin}

#     balance = exchange.fetchBalance(params)

#     balanceFree = balance[coin].get('free')
#     balanceUsed = balance[coin].get('used')
#     balanceTotl = balance[coin].get('total')

#     return {
#         'params'      : params,
#         'subAcct'     : subAcct,
#         'balanceUsed' : balanceUsed,
#         'balanceFree' : balanceFree,
#         'balanceTotl' : balanceTotl
#     }
