DEP, use websocket
# fetchPositions ***************************************************************
#   open or closed
#   position['contracts'] [!= 0|== 0]:

# from getOrderHistoryQ.py
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[3] / 'ordersCreating/gcf_aroonHTFs')) # fn_getExchangeForThisSubAcct in fns_ccxt
from fns_ccxt import *
import pandas as pd
# pd.options.display.float_format = '{:,.4f}'.format

# thisSymbol = fn_phemexSymbolFromTVsymbol('ftm')                     #|||||   not used here
# print('thisSymbol:::', thisSymbol)                                         # not used here
params_fetchedPositions = {'settle': 'USDT'} 
# params_fetchedPositions = {'settle': 'USDT', 'symbol': 'CRVUSDT'} 
tuples_tpSlSubaccts =[
    ('10, 1.5', 'sechs' ),
    # ('10, 1.5', 'eins' ),
    # ('10, 2  ', 'zwei' ),
    # ('10, 3  ', 'drei' ),
    # ('5 , 1.5', 'vier' ),
    # ('5 , 2  ', 'five' ),
    # ('5 , 3  ', 'sieben')
    ]

list_openPositions = []
cumsumTotal = 0
for tup in tuples_tpSlSubaccts:
    # thisTP      = tup[0]
    # thisSL      = tup[1]
    thisTpSl    = tup[0]
    # thisSubAcct_old = tup[1]
    thisSubAcct = 'gift' 
    # ********************************************************
    exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
    # ********************************************************  
    list_fetchedPositions = exchange.fetchPositions(params=params_fetchedPositions) 
    pnl_cumSum = 0
    for position in list_fetchedPositions:
        # print(position.get('contracts'))
        if position['contracts'] != 0: # or position['info'].get('size') #open   |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
        # if position['contracts'] == 0: # or position['info'].get('size')   #closed |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
            symbol              = position['info'].get('symbol')
            # symbol              = 'PHEMEX:' + position['info'].get('symbol') + '.P,'
            size_                = float(position['info'].get('size')) #added underscore to not get replaced when updating dash
            side                = position['info'].get('side')
            entry               = float(position['info'].get('avgEntryPrice'))
            mark_stale          = float(position['info'].get('markPriceRp'))
            # get live mark because the one in positions is stale
            # mark_spacetime      = fn_markPrice(symbol)
            mark_spacetime      = 7432.0
            # mark_float          = float(mark_spacetime['markPrice'])
            mark_float          = mark_spacetime
            mark_formatted      = f'{mark_float:.4f}'
            # transactTimeNs      = fn_epochIso(int(mark_spacetime['spacetime']))
            # transactTimeNs      = 7432
            transactTimeNs      = type(fn_epochIso(position['info'].get('transactTimeNs')))
            realizedPNL         = float(position['info'].get('curTermRealisedPnlRv'))
            # unrealizedPNL       = float(position['unrealizedPnl']) # this one IS correct #open
            unrealizedPNL       = 'none (closed pos)'                                      #closed
            if side == 'Buy':
                unrealizedPNL_mine = size * (mark_float - entry)
            elif side == 'Sell':
                unrealizedPNL_mine = size * (entry - mark_float)
            else:
                side == 'wtf'
                # actually when it's closed it's None
                unrealizedPNL_mine = 0
            pnl_lineSum        = unrealizedPNL_mine + realizedPNL
            pnl_cumSum         = pnl_cumSum + pnl_lineSum

            list_openPositions.append((
                thisSubAcct, 
                # thisTpSl, 
                symbol, 
                side, 

                size, 
                # entry, 
                # mark_formatted, 
                # mark_stale,
                # unrealizedPNL_mine, 
                # unrealizedPNL, 
                # realizedPNL, 

                # pnl_lineSum, 
                # pnl_cumSum, 
                transactTimeNs
            ))

#region: debug and extra headers column
            # # for debug
            # df_openPositions = pd.DataFrame(list_openPositions, columns=(
            #                 'thisSubAcct', 'thisTpSl', 'symbol', 'side', 
            #                 'size', 'entry', 'mark', 
            #                 'unrealizedPNL_mine', 'realizedPNL', 'unrealizedPNL', 
            #                 'cumsumSub', 'cumsumTotal', 'transactTimeNs'))      
            # print(df_openPositions)
            # quit()
    # list_openPositions.append((
    #             'thisSubAcct', 'thisTpSl', 'symbol', 'side', 
    #             'size', 'entry', 'mark', 'mark_stale',
    #             'unrealizedPNL_mine', 'realizedPNL', 'unrealizedPNL', 
    #             'cumsumSub', 'cumsumTotal', 'transactTimeNs'
    #     ))
#endregion
    
df_openPositions = pd.DataFrame(list_openPositions, columns=(
                'thisSubAcct', 
                # 'thisTpSl', 
                'symbol', 
                'side', 
                
                'size', 
                # 'entry', 
                # 'mark', 
                # 'mark_stale',
                # 'unrealizedPNL_mine', 
                # 'unrealizedPNL', 
                # 'realizedPNL', 

                # 'pnl_lineSum', 
                # 'pnl_cumSum', 
                'transactTimeNs')).tail(20)
print(df_openPositions);quit()
sr_openPositions_coins = df_openPositions['symbol']

# print(sr_openPositions_coins.tolist())
# print("\n".join(sr_openPositions_coins.tolist()))
# print(", ".join(sr_openPositions_coins.tolist()))
# print(", ".join(sr_openPositions_coins.tolist()[-10:]))
### print(",\n".join(sr_openPositions_coins.tolist()))
### print(", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in sr_openPositions_coins.tolist()))
### 
### print(sr_openPositions_coins)
