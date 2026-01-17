#region: imports, api
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_placeOrderLoop'))
from fns_ccxt import *
import pandas as pd
from tabulate import tabulate
from decimal import Decimal

thisSubAcct = 'gift' 
coin        = 'flm' 
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
exchange      = fn_getExchangeForThisSubAcct(thisSubAcct)

params_fetchMyTrades = {
                              'symbol': symbol_phemex, # comment out for all (1of2) #||||||||||||||||||||||||||||||||
                              'currency': 'USDT', 
                              'ordType'  : '', # see below for number
                              'start': fn_epochIso('2025-10-30 00:00:00'), 
                            #   'end'  : fn_epochIso('2025-09-08 07:39:00'), 
                              'offset': 0, 'limit': '200', 'withCount':''
                              } # currency*, start*, end*, offset*, limit*
all_trades = []

while True:
    json_fetchMyTrades = exchange.fetch_my_trades(params=params_fetchMyTrades)
    
    # when 'withCount': True, Access total_count and trades this way
    total_count = json_fetchMyTrades['total_count']
    trades      = json_fetchMyTrades['trades']
    all_trades.extend(trades)
    # print('vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')
    # print(f'offset before from params {params_fetchMyTrades["offset"]}')
    # print(f'total count this batch   :: {total_count}')
    # print(f'len(json_fetchMyTrades)X:: {len(json_fetchMyTrades)}')
    # print(f'trades in this batch     :: {len(trades)}')
    # print(f'all_trades running total :: {len(all_trades)}')
    
    
    params_fetchMyTrades['offset'] += 200  # Move to the next batch
    # print(f'offset after {params_fetchMyTrades["offset"]}^^^^^^^^^^^^^^^^^^^')
   
    if len(trades) < 200:
        # print(f'that was less than 200 so stopping here')
        break # this would be the last one

print(f'all_trades running total :: {len(all_trades)}')
# print(all_trades)
# region just info key, which is phemex's--don't need/want ccxt's
list_justInfo = []
for infoKey in all_trades:
    list_justInfo.append(
        infoKey['info']
    )
#endregion
#region: df stuff
# df_trades = pd.DataFrame(list_justInfo)
# df_trades['createdAt']  = df_trades['createdAt'].apply(lambda x: str(fn_epochIso(x))[:-9])
# df_trades['side']       = df_trades['side'].apply(lambda x: 'Buy the'  if x == '1' else
#                                                             'Sell the' if x == '2' else 'error_side')
# df_trades['posSide']    = df_trades['posSide'].apply(lambda posSide: 'Long'   if posSide == '1' else                   # 'Long (merged)'   
#                                                                      'Short'  if posSide == '2' else                   # 'Short (merged)'  
#                                                                      'Merged' if posSide == '3' else 'error_posSide')  # 'Merged (onewway)'
# df_trades['execStatus'] = df_trades['execStatus'].apply(lambda execStatus: 'Maker' if execStatus == '6' else    
#                                                                            'Taker' if execStatus == '7' else  'execStatus is other, see https://phemex-docs.github.io/#overview')  
# df_trades['ordType']    = df_trades['ordType'].apply(lambda ordType: 'Market'          if ordType == '1' else                   
#                                                                      'Limit'           if ordType == '2' else                   
#                                                                      'Stop'            if ordType == '3' else                    
#                                                                      'StopLimit'       if ordType == '4' else                    
#                                                                      'MarketIfTouched' if ordType == '5' else                    
#                                                                      'LimitIfTouched'  if ordType == '6' else 'error_ordType')
# # df_trades = df_trades.sort_values(by=['symbol', 'createdAt'], ascending=[True, True])
# df_trades = df_trades[['createdAt', 'symbol', 'orderQtyRq', 'execQtyRq', 'side', 'posSide', 'priceRp', 'execPriceRp', 'execFeeRv', 'feeRateRr', 'execStatus', 'ordType']]
# print(df_trades)
#endregion
# for trade in list_justInfo:
#     print(trade['symbol'])
coins_unique = list(set(trade['symbol'] for trade in list_justInfo))
tableDate = [] # for tabulate
headers=[
    # 'execId',
    "coin", 
    'spaceTime',        
    "buySell", 
    "posSide",
    "s_order", 
    "s_fill",         
    "posTotal",
    # 'neededToFill', working fine but needed the room to display
    # "fillTally",    working fine but needed the room to display
    "order_openedClosed", 
    "pos_status",
    "pnl",
    "thisSubAcct"
]
pnl = 0
for symbol in coins_unique:    
    # this coin's trades
    trades_thiscoin = [trade for trade in list_justInfo if trade['symbol'] == symbol]
    # because pagination ruins the sort somewhere
    trades_thiscoin = sorted(trades_thiscoin, key=lambda x: x['createdAt'])
#region: ok
    counter = 1
    for trade in trades_thiscoin:
        # print(trade['createdAt'],trade['symbol'])
        counter += 1
    # print('---------------------------------------------')
#endregion


    # begin building position loop -------------------------------------------------------------------------------------
    posTotal           = 0 # reset for each position
    fillTally          = 0 # use when trade is only partially filled initially
    
    order_openedClosed = 'open, closed, partially?'
    pos_status         = 'positins status waiting, ARCHIVE'
    neededToFill       = 7432
    posIDs             = set()
    
    for trade in trades_thiscoin:
        
        symbol       = trade['symbol']
        size_ordered = Decimal(trade['orderQtyRq'])
        size_filled  = Decimal(trade['execQtyRq'])
        buySell      = {'1': 'Buy the', '2': 'Sell the'}.get(trade['side'], 'error_side')
        shortLong    = {'1': 'Long', '2': 'Short', '3': 'Merged'}.get(trade['posSide'], 'error_posSide') 
        createdAt    = trade['createdAt']
        execId       = trade['execId']
        
        
        # OPEN -- if sell-the-short or buy-the-long (opening a pos)=====================================================
        if buySell == 'Sell the' and shortLong == 'Short' or buySell=='Buy the' and shortLong == 'Long':
            if size_ordered == size_filled:
                order_openedClosed = 'opened fully, immediately'
                neededToFill     = size_ordered - size_filled # should equal 0
                pos_status       = f'waiting for buy-the-short to complete pos (but you can still add by selling more)'
                posTotal         = posTotal + size_filled
                # every time you add to the posTotal, save the id
                posIDs.add(execId)
                # fillTally        = 0 # reset, because;...no, shouldn't be set here, at all
            elif size_ordered > size_filled:
                # now we have to start keeping track of this '''size_ordered''' and tally '''size_filled''', because 
                # when fillTally == currentSizeOrdered, it's opened fully
                currentSizeOrdered =  size_ordered # REDUNDANT
                fillTally          += size_filled
                neededToFill       =  size_ordered - size_filled
                
                # when it's partial, it could either either incremental (adds) or final (one that closes)*******
                if size_ordered > fillTally:
                    order_openedClosed = 'opened partially'
                    pos_status       = f'waiting on {neededToFill} more to finish opening fully'
                    posTotal         = posTotal + size_filled
                    # every time you add to the posTotal, save the id
                    posIDs.add(execId)
                    # fillTally        += size_filled # done above now
                elif size_ordered == fillTally:
                    order_openedClosed = "opened fully, finally"
                    pos_status       = f'waiting for buy-the-short to complete pos (but you can still add by selling more)'
                    posTotal         = posTotal + size_filled
                    # every time you add to the posTotal, save the id
                    posIDs.add(execId)
                    # fillTally        += size_filled # done above now
                else:
                    order_openedClosed = "ERROR partial"
                    pos_status       = f'{size_ordered} == {fillTally}'
                
        # CLOSE -- if buy-the-short or sell-the-long (closing a pos)====================================================
        elif (buySell == 'Buy the' and shortLong == 'Short') or (buySell=='Sell the' and shortLong == 'Long'):
            if size_ordered == size_filled:
                order_openedClosed = 'closed fully, immediately'
                neededToFill     = 0
                posTotal         = posTotal - size_filled # should equal 0
                # every time you subtract from posTotal, save the id
                posIDs.add(execId)
                fillTally        = size_filled
                if posTotal > 0:
                    pos_status= f'but posTotal::{posTotal} still > 1'
                elif posTotal == 0:
                    # now that position is closed, get pnl
                    trades_thisPosOnly = [trade for trade in trades_thiscoin if trade["execId"] in posIDs]
                    pnl = calculate_pnl(trades_thisPosOnly)['realised_pnl']
                    pos_status= f'posTotal=0, we now have a complete position, here\'s the pnl: {pnl}'
                    # and empty the execId set for ready next one
                    posIDs = set()
                else:
                    pos_status= f'giirls: wad just happened!'
                
                # **********************************************************************************************
            elif posTotal - size_filled > 0:
                order_openedClosed = 'closed partially'
                neededToFill     = posTotal - size_filled
                posTotal         = posTotal - size_filled
                # every time you subtract from posTotal, save the id
                posIDs.add(execId)
                fillTally        += size_filled
                pos_status       = f'waiting on {neededToFill} more to finish closing fully'
            else:
                order_openedClosed = 'closed fully, finally'
                neededToFill     = posTotal - size_filled
                posTotal         = posTotal - size_filled
                # every time you subtract from posTotal, save the id
                posIDs.add(execId)
                fillTally        += size_filled
                if posTotal > 0:
                    pos_status= f'but posTotal::{posTotal} still > 1'
                elif posTotal == 0:
                    # now that position is closed, get pnl
                    trades_thisPosOnly = [trade for trade in trades_thiscoin if trade["execId"] in posIDs]
                    pnl = calculate_pnl(trades_thisPosOnly)['realised_pnl']
                    pos_status= f'posTotal is {posTotal}, we FINALLY have a complete position, here\'s the pnl: {pnl}'
                    # and empty the execId set for ready next one
                    posIDs = set()
                else:
                    pos_status= f'guhhs: wut juss happened!'
        else:
            order_openedClosed = f'{buySell} {shortLong}'
            pos_status = 'girls, what just happened?'
        if size_ordered == fillTally:
            fillTally = 0
        
        tableDate.append([
            # execId,
            symbol,          
            str(fn_epochIso(createdAt))[:-16]       ,             
            buySell         ,
            shortLong       ,
            size_ordered    ,
            size_filled     ,            
            posTotal,
            # neededToFill,
            # fillTally,
            order_openedClosed,
            pos_status,
            pnl,
            thisSubAcct
            ])
        # reset after it's 'recorded' in table
        pnl = 0
        

print(tabulate(tableDate, headers, tablefmt="pipe"))
import datetime
print(datetime.datetime.now())
    