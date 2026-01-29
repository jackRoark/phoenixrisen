# functions that query ccxt
# # first one from openOrdersPositions.py
if __name__ == "__main__":
    pass

import ccxt
from fns_misc import *
import math
print('this is fns_ccxt from gcf_pSAR')

# exchange is now called each time to get the right api key
def fn_getExchangeForThisSubAcct(subAcct):
    dict_subAccts = {
        'apiKey_gift'   : '31ab9955-959d-432a-a9e0-2b11f08a924b',
        'apiKey_eins'   : '6ffb8dea-4c57-43f4-9f62-e22279f0c465',
        'apiKey_zwei'   : 'e1dad321-e8c5-4acd-8d55-dce40bf789d5',
        'apiKey_drei'   : 'e3a3503c-84dd-4956-83cc-f255fdb52e4e',
        'apiKey_vier'   : '4dbba846-3662-471e-b6ec-ecf485bb4d91',
        'apiKey_five'   : '1ded46c6-9f0e-4397-b3f8-458f60bfc789',
        'apiKey_sechs'  : '9d53b40f-ed02-4b22-836b-caaa73799a35',
        'apiKey_sieben' : 'a3bf3270-3987-4c1f-8f2b-14d9d8fab1d0',
        'apiKey_acht'   : '153a1c4c-03a3-45a5-8481-194835a19af4',
        'apiKey_neun'   : '40111d21-3d98-439f-b929-3cccfa4df516',
        'secret_gift'   : '_6j015KLO0kHb2c3rY--RF7VfV1uUG68UjkbmDXnfckwMTM4MWQ4MC0yZDNkLTQ1MTAtOTY4MC1iN2RmOGY1Mjg1MGE',
        'secret_eins'   : 'EcSG4rQzYqMEipxBggRxoZMlLmFglWS_0SZUxGszv6RjYzk4ZTFjNS0wZjc0LTRlMWUtOGEyZS1jOGI5ZjIyYTc4YWE',
        'secret_zwei'   : 'iNYTkYGUn-h9h-SXpPdudZZKt6Xw8EO7TomK5GXI-mI2ODYyNDZjMC1hYmIxLTRlYTItYmFmMS00NThhNGFmYzE2ZGY',
        'secret_drei'   : '4mgwiMQjjRsR0qOYge-XtD4CdjZsIfIy5rYfqfOtWYQyMDdjMGU5MS1kYWVhLTQ2NDEtOGEyYS0zZmYwYjdmYmVlMTY',
        'secret_vier'   : 'VFaB-ro8wAt5Z-1vEbgYmBaRuysrk9bzkAqCISpjAHJiNGE3ZWQ5OC1iMTI1LTQ4NGItOGNkYi05OWM0M2RiZmViMWE',
        'secret_five'   : 'U0x4UUILUIApyISw4n-PTOrH0_JJcQRnz03OQ_Sacwk2YjVkNzU0OS1jODkzLTQxMTMtODBjYy0yNDBkZTI1ZWQ5ZDQ',
        'secret_sechs'  : 'yGsymfbuLDgupuR7hNJ6saM483Gx10RrJU_CD8Svd0RkZTY5N2NmNC1iZjdiLTQ0ZjUtYmQxNi05NmViZWRhMWIyODQ',
        'secret_sieben' : 'KW5U2vllkNg3vVRlg9vHC0jZKkjPD5UGZPqu_iZyqMc1NmVlY2I5My0wNmJlLTQ1YjUtOWFhMi01NGUxZTRhNGIwMTM',
        'secret_acht'   : 'hLGOo04Rt-vS9U3bZ_Vi9NFIoSVXuqbUVc4vp2DbtikxMDE4N2JkZi0xMDljLTQyNjQtYTY2OS0yYmFmYTA1ZDA1ZTQ',
        'secret_neun'   : 'NwtQBzu-sXgDIS9p6okSOHao4HB6lkGjX51Z2RMjRKhjYWQ1ZDBmZS05MjlmLTQ1NWUtODkxNy0wODc2MjAwNDhlYjI'
}
    thisApiKey = ('apiKey_' + subAcct) 
    thisSecret = ('secret_' + subAcct) 
    apiKey = dict_subAccts.get(thisApiKey) 
    secret = dict_subAccts.get(thisSecret) 
    global exchange
    exchange = ccxt.phemex({
        'apiKey': apiKey,
        'secret': secret,
        'options': {
            'defaultType': 'swap',
            'enableRateLimit': True,
            'verbose': True
        }
    })
    # markets = exchange.load_markets()
    return exchange, apiKey, secret
# test = fn_getExchangeForThisSubAcct('five')
# test = fn_getExchangeForThisSubAcct('asdf')
# print(test)

# apparently phemex doesn't have accountPosition (no 's') for ccxt to make a
# fetch_position with, so do list way
# add condition to return the whole list
def fn_positionAlreadyOpen(phemexSymbol, subAcct):
    params = {'settle': 'USDT'}
    exchange, _, _ = fn_getExchangeForThisSubAcct(subAcct)
    # ^^ already called in SLsUpdate.py
    positions = exchange.fetch_positions(params=params) # tag fetchPositions
    openPositions_list = []
    for position in positions:
        if position.get("contracts") > 0:
            openPositions_list.append(position['info'].get("symbol"))    
    # print(openPositions_list)
    if phemexSymbol == 'all':
        return openPositions_list
    elif phemexSymbol in openPositions_list:
        return True
    else:
        return False
phemSymbol = fn_phemexSymbolFromTVsymbol('acu'.upper())
# print('phemSymbol::', phemSymbol)
# print("fn_positionAlreadyOpen(phemSymbol, 'gift')::", fn_positionAlreadyOpen(phemSymbol, 'gift'))
# print("fn_positionAlreadyOpen('all', 'five')::", fn_positionAlreadyOpen('all', 'five'))

# number of contracts calculated for 3% of account (from scratch_fn_contractQty)
# (how many order multiples to order)
def fn_contractQty(symbolPhemex, tv_close, percentOfAccount, subAcct):

    # first see how much money you gonna bet--------------------------------1of3
    # params  = {"code":"USDT"}
    # exchange = fn_getExchangeForThisSubAcct(subAcct)
    # balance = exchange.fetchBalance(params)
    # balanceFree = balance['USDT'].get('free')
    balanceFree = 100 # hardcoded until I save a period check in shared memory
    # print('balanceFree:::::::::::::::::', balanceFree)

    balance3p = balanceFree * percentOfAccount
    # print('balance3p:::::::::::::::::::', balance3p)

    maxLeverage = fn_maxLeverage(symbolPhemex) # in fns_misc.py

    # print('maxLeverage:::::::::::::::::', maxLeverage)

    leveragedPower = balance3p * maxLeverage
    # print('leveragedPower::::::::::::::', leveragedPower)


    # now see how much each om cost-----------------------------------------2of3
    contractSize_ = fn_contractSize(symbolPhemex) # in fns_misc.py
    # print('contractSize_:::::::::::::::', contractSize_)
    
    # print('tv_close::::::::::::::::::::', tv_close)

    contractCost_USDT   = contractSize_ * float(tv_close)
    # print('contractCost_USDT:::::::::::', contractCost_USDT)

    # now see how many om in USDT you can buy with your leveragedPower------3of3
    maxContractsBuy_USDT = leveragedPower / contractCost_USDT
    # print('maxContractsBuy_USDT::::::::', maxContractsBuy_USDT)

    # floor the USDT
    maxContractsBuy_USDT_floor = math.floor(maxContractsBuy_USDT)
    # print('maxContractsBuy_USDT_floor::', maxContractsBuy_USDT_floor)

    # now convert contracts in USDT to contracts in coin 
    maxContractsBuy_coin = maxContractsBuy_USDT_floor * contractSize_
    # print('maxContractsBuy_coin::::::::', maxContractsBuy_coin)

    return maxContractsBuy_coin
# print('fn_contractQty::::::::::::::', fn_contractQty(fn_phemexSymbolFromTVsymbol('sol'), 100.039, 0.03, 'acht'))
# if __name__ == "__main__":
#     print('foo wtf fn_contractQty::🌟', fn_contractQty(fn_phemexSymbolFromTVsymbol('pippin'), 0.48989, 0.03, 'gift'))

# import time
def fn_markPrice(symbol):
    # start_ns = time.perf_counter_ns()  # Start timestamp in nanoseconds
    # print(f"Start time (ns): {start_ns}")   
    
    # exchange = fn_getExchangeForThisSubAcct('eins')
    # list_fetchTicker = exchange.fetchTicker(symbol=symbol)   
    # markPrice = float(list_fetchTicker['info'].get('markPriceRp')) # see also 'close', 'last'
    # spacetime = list_fetchTicker['info'].get('timestamp')
    
    # faster via phemex directly. now < 1s, ccxt > 2s
    response = requests.get(f'https://api.phemex.com/md/v2/ticker/24hr?symbol={symbol}')
    data = response.json()
    phemMarkPrice = data['result']['markPriceRp']
    phemSpaceTime = data['result']['timestamp']
    
    # end_ns = time.perf_counter_ns()  # End timestamp in nanoseconds
    # print(f"End time (ns): {end_ns}")

    # delta_ns = end_ns - start_ns  # Calculate the time difference
    # print(f"Elapsed time (ns): {delta_ns}")
    # print(f"Elapsed time (s): {delta_ns/ 1e9 }")
    
    return {
        # 'markPrice' : markPrice, 
        # 'spacetime' : spacetime, 
        # 'phemMarkPrice' : phemMarkPrice,
        # 'phemSpaceTime' : phemSpaceTime
        'markPrice' : float(phemMarkPrice), 
        'spacetime' : phemSpaceTime
        }

# mark_spacetime = fn_markPrice(fn_phemexSymbolFromTVsymbol('aUction'))
# print(type(mark_spacetime))
# print(mark_spacetime['spacetime'], mark_spacetime['markPrice'])
# mark_spacetime__mark = fn_markPrice(fn_phemexSymbolFromTVsymbol('aUction'))['markPrice']
# print(mark_spacetime__mark)
# print(fn_markPrice('BTCUSDT'))




# print(fn_positionAlreadyOpen('COREUSDT', 'neun'))
# passing in an expired sub-acct doesn't crash it if the request is for public data?
