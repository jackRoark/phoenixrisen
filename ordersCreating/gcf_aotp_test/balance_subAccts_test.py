# from balance.py, for testing subAcct selection
# temporarily rename to main.py or copy-paste into main.py

from fns_ccxt import *

# print(fetchBalance_forThisSubAcct('USD', 'eins'))
# print(fetchBalance_forThisSubAcct('USDT', 'eins'))
# print(fetchBalance_forThisSubAcct('USD', 'zwei'))
# print(fetchBalance_forThisSubAcct('USDT', 'zwei'))

def fn_orderCreate_response(subAcct):# from balance.py, for testing subAcct selection

    # subAcct = 'zwei'
    paramsUSD  = {"code":"USD"}
    paramsUSDT = {"code":"USDT"}
    
    # ********************************************************
    exchange = fn_getExchangeForThisSubAcct(subAcct)
    # ********************************************************
    
    balanceUSD  = exchange.fetchBalance(paramsUSD )
    balanceUSDT = exchange.fetchBalance(paramsUSDT)

    balanceFree_USD  = balanceUSD['USD'].get('free')
    balanceUsed_USD  = balanceUSD['USD'].get('used')
    balanceTotl_USD  = balanceUSD['USD'].get('total')
    balanceFree_USDT = balanceUSDT['USDT'].get('free')
    balanceUsed_USDT = balanceUSDT['USDT'].get('used')
    balanceTotl_USDT = balanceUSDT['USDT'].get('total')

    return {
        'balanceFree_USD' : balanceFree_USD ,
        'balanceUsed_USD' : balanceUsed_USD ,
        'balanceTotl_USD' : balanceTotl_USD ,
        'balanceFree_USDT': balanceFree_USDT,
        'balanceUsed_USDT': balanceUsed_USDT,
        'balanceTotl_USDT': balanceTotl_USDT
    }
subAcct = 'five'
print(f'{subAcct}:::{fn_orderCreate_response(subAcct)}')