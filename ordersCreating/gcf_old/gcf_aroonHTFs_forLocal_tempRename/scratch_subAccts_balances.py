# D:\_\gitRepos\phoenixRisen>C:/Users/newye/AppData/Local/Programs/Python/Python39/python.exe d:/_/gitRepos/phoenixRisen/ordersCreating/gcf_aroonHTFs_forLocal/scratch_subAccts_openPositionsThisSymbol.py (ONE way of doing it)

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'ordersCreating/gcf_aroon_v3')) #sql includes

from fns_ccxt import *
import datetime

tuples_tpSlSubaccts =[
    # (10, 1.5, 'gift' ),
    # (10, 1.5, 'eins' ),
    # (10, 2  , 'zwei' ),
    # (10, 3  , 'drei' ),
    # (5 , 1.5, 'fier' ),
    # (5 , 2  , 'five' ),
    # (5 , 3  , 'sechs'),
    # (5 , 3  , 'sieben'),
    # (5 , 3  , 'acht'),
    # (5 , 3  , 'neun'),
    (5 , 3  , 'zehn')
    ]

# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ PLACE ORDER LOOP $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
cumFree = cumUsed = cumTotl = 0
for tup in tuples_tpSlSubaccts:
    # print(f'tp::{tup[0]} sl::{tup[1]} sub-acct::{tup[2]}')
    thisTP      = tup[0]
    thisSL      = tup[1]
    thisSubAcct = tup[2]
    
    paramsUSD  = {"code":"USD"}
    paramsUSDT = {"code":"USDT"}
    # ********************************************************
    exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
    # ********************************************************    
    # balanceUSD  = exchange.fetchBalance(paramsUSD )
    balanceUSDT = exchange.fetchBalance(paramsUSDT)

    # balanceFree_USD  = balanceUSD['USD'].get('free')
    # balanceUsed_USD  = balanceUSD['USD'].get('used')
    # balanceTotl_USD  = balanceUSD['USD'].get('total')
    balanceFree_USDT = balanceUSDT['USDT'].get('free')
    balanceUsed_USDT = balanceUSDT['USDT'].get('used')
    balanceTotl_USDT = balanceUSDT['USDT'].get('total')

    print(f'{datetime.datetime.now()} {thisSubAcct} '
          f'({thisTP}/{thisSL})'
          f'   {balanceFree_USDT:.2f}'
          f' + {balanceUsed_USDT:.2f}'
          f' = {balanceTotl_USDT:.2f}'
    )
    cumFree = cumFree + balanceFree_USDT
    cumUsed = cumUsed + balanceUsed_USDT
    cumTotl = cumTotl + balanceTotl_USDT
print(f'cumFree::{cumFree:.2f} + cumUsed::{cumUsed:.2f} = cumTotl::{cumTotl:.2f}')
    