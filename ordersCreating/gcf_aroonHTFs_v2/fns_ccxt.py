# functions that query ccxt
# # first one from openOrdersPositions.py

import ccxt
# import config # for deta only now
from fns_misc import fn_intialAndMaintMargin, fn_contractSize, fn_phemexSymbolFromTVsymbol
import math

# exchange is now called each time to get the right api key
def fn_getExchangeForThisSubAcct(subAcct):
    dict_subAccts = {
        'apiKey_eins'   : '6ffb8dea-4c57-43f4-9f62-e22279f0c465',
        'apiKey_zwei'   : 'e1dad321-e8c5-4acd-8d55-dce40bf789d5',
        'apiKey_drei'   : 'e3a3503c-84dd-4956-83cc-f255fdb52e4e',
        'apiKey_fier'   : '4dbba846-3662-471e-b6ec-ecf485bb4d91',
        'apiKey_five'   : '1ded46c6-9f0e-4397-b3f8-458f60bfc789',
        'apiKey_sechs'  : '9d53b40f-ed02-4b22-836b-caaa73799a35',
        'apiKey_sieben' : 'a3bf3270-3987-4c1f-8f2b-14d9d8fab1d0',
        'apiKey_acht'   : '153a1c4c-03a3-45a5-8481-194835a19af4',
        'secret_eins'   : 'EcSG4rQzYqMEipxBggRxoZMlLmFglWS_0SZUxGszv6RjYzk4ZTFjNS0wZjc0LTRlMWUtOGEyZS1jOGI5ZjIyYTc4YWE',
        'secret_zwei'   : 'iNYTkYGUn-h9h-SXpPdudZZKt6Xw8EO7TomK5GXI-mI2ODYyNDZjMC1hYmIxLTRlYTItYmFmMS00NThhNGFmYzE2ZGY',
        'secret_drei'   : '4mgwiMQjjRsR0qOYge-XtD4CdjZsIfIy5rYfqfOtWYQyMDdjMGU5MS1kYWVhLTQ2NDEtOGEyYS0zZmYwYjdmYmVlMTY',
        'secret_fier'   : 'VFaB-ro8wAt5Z-1vEbgYmBaRuysrk9bzkAqCISpjAHJiNGE3ZWQ5OC1iMTI1LTQ4NGItOGNkYi05OWM0M2RiZmViMWE',
        'secret_five'   : 'U0x4UUILUIApyISw4n-PTOrH0_JJcQRnz03OQ_Sacwk2YjVkNzU0OS1jODkzLTQxMTMtODBjYy0yNDBkZTI1ZWQ5ZDQ',
        'secret_sechs'  : 'yGsymfbuLDgupuR7hNJ6saM483Gx10RrJU_CD8Svd0RkZTY5N2NmNC1iZjdiLTQ0ZjUtYmQxNi05NmViZWRhMWIyODQ',
        'secret_sieben' : 'KW5U2vllkNg3vVRlg9vHC0jZKkjPD5UGZPqu_iZyqMc1NmVlY2I5My0wNmJlLTQ1YjUtOWFhMi01NGUxZTRhNGIwMTM',
        'secret_acht'   : 'hLGOo04Rt-vS9U3bZ_Vi9NFIoSVXuqbUVc4vp2DbtikxMDE4N2JkZi0xMDljLTQyNjQtYTY2OS0yYmFmYTA1ZDA1ZTQ'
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
    markets = exchange.load_markets()
    return exchange

# apparently phemex doesn't have accountPosition (no 's') for ccxt to make a
# fetch_position with, so do list way
def fn_positionAlreadyOpen(phemexSymbol, subAcct):
    params = {'settle': 'USDT'}
    exchange = fn_getExchangeForThisSubAcct(subAcct)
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
# phemSymbol = fn_phemexSymbolFromTVsymbol('AMBUSDT.P')
# print(phemSymbol)
# print(fn_positionAlreadyOpen(phemSymbol, 'eins'))

# number of contracts calculated for 3% of account (from scratch_fn_contractQty)
# (how many order multiples to order)
def fn_contractQty(symbol_phemex, tv_close, percentOfAccount, subAcct):
    params  = {"code":"USDT"}
    exchange = fn_getExchangeForThisSubAcct(subAcct)
    balance = exchange.fetchBalance(params)
    balanceFree  = balance['USDT'].get('free')
    print('balanceFree', balanceFree)
    maxLeverage = fn_intialAndMaintMargin(symbol_phemex).get('maxLeverage')
    print('maxLeverage', maxLeverage)
    contractSize_ = fn_contractSize(symbol_phemex)
    print('contractSize_', contractSize_)
    
    balance3p      = balanceFree * percentOfAccount
    leveragedPower = balance3p * maxLeverage
    print('leveragedPower', leveragedPower)
    contractCost   = contractSize_ * tv_close
    print('contractCost', contractCost)
    print(exchange.fetchTicker(symbol=symbol_phemex)['info'].get('markPriceRp'))
    contractCost   = contractSize_ * float(exchange.fetchTicker(symbol=symbol_phemex)['info'].get('markPriceRp'))
    print('contractCost2', contractCost)
    maxQtyBuyContracts_gross = leveragedPower / contractCost
    print('maxQtyBuyContracts_gross', maxQtyBuyContracts_gross)
    maxQtyBuyContracts   = math.floor(maxQtyBuyContracts_gross)
    print('maxQtyBuyContracts', maxQtyBuyContracts)

    return maxQtyBuyContracts
print('fn_contractQty:::', fn_contractQty(fn_phemexSymbolFromTVsymbol('mav'), 111111111, 0.03, 'acht'))

def fn_markPrice(symbol):
    exchange = fn_getExchangeForThisSubAcct('eins')
    list_fetchTicker = exchange.fetchTicker(symbol=symbol)   
    markPrice = list_fetchTicker['info'].get('markPriceRp') # see also 'close', 'last'
    spacetime = list_fetchTicker['info'].get('timestamp')
    return {'markPrice' : markPrice, 'spacetime' : spacetime}
mark_sxacetime = fn_markPrice(fn_phemexSymbolFromTVsymbol('aUction'))
# print(type(mark_spacetime))
# print(mark_spacetime['spacetime'], mark_spacetime['markPrice'])
