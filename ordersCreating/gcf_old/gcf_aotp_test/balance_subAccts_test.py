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

tuples_tpSlSubaccts = [
    (10, 1.5, 'eins' ),
    (10, 2  , 'zwei' ),
    (10, 3  , 'drei' ),
    (5 , 1.5, 'fier' ),
    (5 , 2  , 'five' ),
    (5 , 3  , 'sechs')
]
for tup in tuples_tpSlSubaccts:
    print(f'tp::{tup[0]} sl::{tup[1]} sub-acct::{tup[2]}')
    thisTP      = tup[0]
    thisSL      = tup[1]
    thisSubAcct = tup[2]
    
    print(f'{thisSubAcct}:::{fn_orderCreate_response(thisSubAcct)}')

see ordersCreating\gcf_aroonHTFs_forLocal_tempRename\scratch_subAccts_balances.py    