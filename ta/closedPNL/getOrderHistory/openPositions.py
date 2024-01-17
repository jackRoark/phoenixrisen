# from getOrderHistoryQ.py

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[3] / 'ordersCreating/gcf_aroonHTFs')) # fn_getExchangeForThisSubAcct in fns_ccxt
from fns_ccxt import *
import pandas as pd

thisSymbol = fn_phemexSymbolFromTVsymbol('ftm')                     #|||||
print('thisSymbol:::', thisSymbol)
params_fetchedPositions = {'settle': 'USDT'} 
tuples_tpSlSubaccts =[
    (10, 1.5, 'eins' ),
    (10, 2  , 'zwei' ),
    (10, 3  , 'drei' ),
    (5 , 1.5, 'fier' ),
    (5 , 2  , 'five' ),
    (5 , 3  , 'sechs')
    ]

list_openPositions = []
cumsumTotal = 0
for tup in tuples_tpSlSubaccts:
    thisTP      = tup[0]
    thisSL      = tup[1]
    thisSubAcct = tup[2]
    # ********************************************************
    exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
    # ********************************************************  
    list_fetchedPositions = exchange.fetchPositions(params=params_fetchedPositions) 
    cumsumSub = 0
    for position in list_fetchedPositions:
        # print(position.get('contracts'))
        if position['contracts'] != 0:
            symbol             = position['info'].get('symbol')
            size               = float(position['info'].get('size'))
            entry              = float(position['info'].get('avgEntryPrice'))
            mark               = float(position['info'].get('markPriceRp'))
            realizedPNL        = float(position['info'].get('curTermRealisedPnlRv'))
            unrealizedPNL      = float(position['unrealizedPnl'])
            unrealizedPNL_mine = float(size)*(float(entry)-float(mark))
            cumsumSub          = cumsumSub   + unrealizedPNL_mine
            cumsumTotal        = cumsumTotal + unrealizedPNL_mine
            transactTimeNs     = epochIso(int(position['info'].get('transactTimeNs')))
            # print(
            #         # f' unrealizedPNL::{" " if float(unrealizedPNL) > 0 else ""}{float(unrealizedPNL):.4f} '
            #         f' sub-acct::{thisSubAcct} {symbol}'
            #         f' {size}*({entry:.4f}-{mark:.4f}={unrealizedPNL_mine:.5f}'
            #         f' unrealizedPNLccxt::{unrealizedPNL:.5f} '
            #         f' myUnrealzied::{unrealizedPNL_mine:.5f}'
            #         f' realizedPNL:: {realizedPNL:.5f}'
            #         f' transactTimeNs::{transactTimeNs}'
            #     )
            list_openPositions.append((
                thisSubAcct, symbol, size, entry, mark, 
                unrealizedPNL_mine, realizedPNL, unrealizedPNL, 
                cumsumSub, cumsumTotal, 
                transactTimeNs
            ))
        # list_openPositions.append((
        #         'a', 'a', 'a', 'a', 'a', 
        #         'a', 'a', 'a', 
        #         'a', 'a',
        #         'a'
        #     ))
df_openPositions = pd.DataFrame(list_openPositions, columns=(
                'thisSubAcct', 'symbol', 'size', 'entry', 'mark', 'unrealizedPNL_mine', 'realizedPNL', 'unrealizedPNL', 'cumsumSub', 'cumsumTotal', 'transactTimeNs'))            
print(df_openPositions)
