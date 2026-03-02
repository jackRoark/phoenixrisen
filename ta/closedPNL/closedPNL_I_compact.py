#region: imports, api
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_placeOrderLoop'))
from fns_ccxt import *
# import pandas as pd
from tabulate import tabulate
from decimal import Decimal
print("haven't implementents pagination loop that continues fetching until the API" \
" reports no more results, yet, like closedOrders.py  does")#endregion
thisSubAcct = 'gift'       #||||||||||||||||||||||||||||||||
coin        = ''             #||||||||||||||||||||||||||||||||
dateStart   = '260215_2256'  #||||||||||||||||||||||||||||||||
dateEnd     = ''  #|||||||||||||| leave empty when not needed
dateStart_epoch = fn_epochIso(dateStart)
dateEnd_epoch   = fn_epochIso(dateEnd) if dateEnd != '' else dateEnd
exchange        = fn_getExchangeForThisSubAcct(thisSubAcct)

params_fetchMyTrades = {
                        'symbol': 'deleteOrReplaceBelow', # comment out for all (1of2) #||||||||||||||||||||||||||||||||
                        'currency': 'USDT', 
                        'ordType'  : '', # see below for number
                        'start': dateStart_epoch,
                        'end'  : dateEnd_epoch,
                        # ^^^remember these are trades so this would be the last close time
                        'offset': 0, 'limit': 200, 'withCount': True
                        }
if coin == '':
    del params_fetchMyTrades['symbol']
else:
    symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
    params_fetchMyTrades['symbol'] = symbol_phemex
if dateEnd == '':
    del params_fetchMyTrades['end']

all_trades    = []
list_gottaFix = []
list_winners  = []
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

# region just info key, which is phemex's--don't need/want ccxt's
list_justInfo = []
for infoKey in all_trades:
    list_justInfo.append(
        infoKey['info']
    )
print(f'list_justInfo :: {len(list_justInfo)}')
#endregion

coins_unique = list(set(trade['symbol'] for trade in list_justInfo))
print(f'coins_unique:: {len(coins_unique)}')
# quit()
pnl = 0
tableData = [] # for tabulate

# thisList_gottaFix = ['AVAAIUSDT', 'AVAAIUSDT', 'FHEUSDT', 'MOODENGUSDT', 'RAREUSDT', 'REXUSDT', 'STOUSDT']

for symbol in coins_unique:    
# for symbol in thisList_gottaFix:    
    # this coin's trades
    trades_thiscoin = [trade for trade in list_justInfo if trade['symbol'] == symbol]
    # because pagination ruins the sort somewhere
    trades_thiscoin = sorted(trades_thiscoin, key=lambda x: x['createdAt'])
#region: ok
    ## counter = 1
    ## for trade in trades_thiscoin:
    ##     print(trade['createdAt'],trade['symbol'])
    ##     counter += 1
    ## print('---------------------------------------------')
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
        feeRateRr    = trade['feeRateRr']
        
        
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
                    # pnl = calculate_pnl(trades_thisPosOnly)
                    # print("***", pnl)
                    result = calculate_pnl(trades_thisPosOnly)
                    pnl       = result['realised_pnl']
                    # print("$$$", pnl)
                    roi       = result['roi']
                    timeOpen  = result['timeOpen' ]
                    timeClose = result['timeClose']
                    priceOpen = result['priceOpen']
                    priceClose= result['priceClose']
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
                    # pnl = calculate_pnl(trades_thisPosOnly)
                    # print("***", pnl)
                    result = calculate_pnl(trades_thisPosOnly)
                    pnl       = result['realised_pnl']
                    # print("$$$", pnl)
                    roi       = result['roi']
                    timeOpen  = result['timeOpen' ]
                    timeClose = result['timeClose']
                    priceOpen = result['priceOpen']
                    priceClose= result['priceClose']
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
        
        # check it, copy-paste to _compact.py, if pnl != 0 on top of tableData.append
        if pnl != 0:
            tableData.append([
                symbol,          
                pnl,          
                str(fn_epochIso(result['timeOpen' ]))[5:23],
                str(fn_epochIso(result['timeClose']))[5:23],
                # result['timeOpen' ], I used this when a messed up spacetime was turned--shorter 1762339132000
                # result['timeClose'], I used this when a messed up spacetime was turned--shorter 1762339132000
                buySell         ,
                shortLong       ,
                size_ordered    ,
                # size_filled     ,            
                # posTotal,
                # neededToFill,
                # fillTally,
                # order_openedClosed,
                # pos_status
                priceOpen ,
                priceClose,
                str(result['roi']) + ' %',
                "{:.3f} %".format((abs(priceClose - priceOpen) / priceOpen) * 100),
                feeRateRr
                ])
            
            # send to prefered if a loss, just create list for now
            if pnl < 0:
                list_gottaFix.append(symbol)
            else:
                list_winners.append(symbol)
            # reset after it's 'recorded' in table
            pnl = 0
    
headers=[
    # "#",
    "coin", 
    "size", 
    "pnl",
    "runTot",#"Running Total",
    
    'roi',
    'timeOpen  ',
    'timeClose ',
    # "buySell", 
    
    "side", 
    'priceOpen ',
    'priceClose',
    'delta',
    'feeRateRr'

]
# Sort the data
# x[2] = timeOpen
# x[3] = timeClose
tableData.sort(key=lambda x: x[2], reverse=False) # -->reverse it after you get the runningTotal

# Add row numbers and running total
runningTotal = 0
tableDataWithRowNumbersAndRunningTotal = []

#region: for boxes 1of2 START vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# filenames and indicator top
spaceTime                 =  dateStart
thisFileName_box_as       = 'D:/_/gitRepos/phoenixRisen/ta/boxFiles/box-' + spaceTime + '_closedPNL_v3.pine'
thisFileName_box_as       = 'D:/_/gitRepos/phoenixRisen/ta/boxFiles/closedPNL_I_compact.pine'
thisIndicatorTitle_box_as = "boxes-" + (dateStart)
thisIndicatorTitle_box_as = "closedPNL_I_compact"
# create pine file
print(    
    f'//@version=6\n'
    f'indicator("{thisIndicatorTitle_box_as}", "{thisIndicatorTitle_box_as}", true, max_boxes_count=500)'
    , file=open(thisFileName_box_as, 'w')
)
#endregion for boxes 1of2 END ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


counter_s = 1
for i, row in enumerate(tableData):
    runningTotal += row[1]
    # tableDataWithRowNumbersAndRunningTotal.append([i + 1, *row, runningTotal])
    tableDataWithRowNumbersAndRunningTotal.append([i + 1,        # 
                                                   row[0],       # coin
                                                   row[6],       # size
                                                   row[1],       # pnl
                                                   runningTotal, # 
                                                   
                                                   row[9],       # roi
                                                   row[2],       #  'timeOpen  ',
                                                   row[3],       #  'timeClose ',
                                                #    row[4],       #  "buySell", 
                                                   
                                                   row[5],       #  "side", # "posSide",
                                                   row[7],       #  'priceOpen ',
                                                   row[8],        # 'priceClose',
                                                   row[10],      # 'delta',
                                                #    row[11]       # 'feeRateRr'
                                                   (lambda x: x + " sl" if x == "0.0006" else (x + " limit" if x == "0.0001" else x))(row[11])
                                                   ]                                                
                                                   )
    #region for boxes 2of2 START vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    dateEntered = row[2] # 'timeOpen  ',
    dateExited  = row[3] # 'timeClose ',
    priceUpper  = row[7] # 'priceOpen ',
    priceLower  = row[8] # 'priceClose',
    outcomeWon  = (row[5] == "Long" and row[8] > row[7]) or (row[5] == "Short" and row[8] < row[7])
    outcomeWon  = (row[1] > 0)
    outcomeLost = not outcomeWon
    sideLong    = row[5] == "Long"
    sideShort   = not sideLong
    coin        = row[0]
    roiP        = row[9]
    pnl         = f'{row[1]:.2f}'
    coin_tv     = f"{coin.replace('u1', '1')}.P"
#     print(f'''
# dateEntered::{dateEntered}
# dateExited ::{dateExited }
# priceUpper ::{priceUpper }
# priceLower ::{priceLower }
# outcomeWon ::{outcomeWon }
# outcomeLost::{outcomeLost}
# sideLong   ::{sideLong   }
# sideShort  ::{sideShort  }
# coin       ::{coin       }
# roiP       ::{roiP       }
# pnl        ::{pnl}
# coin_tv    ::{coin_tv}
# ''')
    bLeft        = fn_epochIso(dateEntered)
    bTop         = priceUpper
    bRight       = fn_epochIso(dateExited)
    bBottom      = priceLower
#     print(f'''
# bLeft  {bLeft  }
# bTop   {bTop   }
# bRight {bRight }
# bBottom{bBottom}
# ''')

    # # if "passedLong" in this_m_sr:           
    if outcomeWon and sideLong:
        bBorderColor = "#077741" # green
        bBorderStyle = "line.style_dashed"
        thisLabelStyle = "label.style_label_upper_right"
        thisY          = bBottom
    # elif "passedShort" in this_m_sr:         
    elif outcomeWon and sideShort:
        bBorderColor = "#531818" # red
        bBorderStyle = "line.style_dashed"
        thisLabelStyle = "label.style_label_lower_right"
        thisY          = bTop
    # elif "failedLong" in this_m_sr:
    elif  outcomeLost and sideLong:
        bBorderColor = "#075697" # blue
        bBorderStyle = "line.style_dotted"
        thisLabelStyle = "label.style_label_upper_right"
        thisY          = bBottom
    # elif "failedShort" in this_m_sr:
    elif outcomeLost and sideShort:
        bBorderColor = "#491b52" # fuchsia
        bBorderStyle = "line.style_dotted"
        thisLabelStyle = "label.style_label_lower_right"
        thisY          = bTop
    else:
        a = "WTF"   
    print(
        # f'box_{coin}_{fn_nameFromDate(str(fn_epochIso(dateEntered)))} = '
        f'if syminfo.ticker == "{coin_tv}"'
        f'\n    box_{coin}_{dateStart} = '
        f'box.new('
        f'{bLeft},{bTop},{bRight},{bBottom},'
        f'border_color={bBorderColor},border_width=1,'
        f'border_style={bBorderStyle},extend=extend.none,xloc=xloc.bar_time,'
        f'bgcolor=color.new({bBorderColor}, 99),' 
        f'text_color=color.white,'
        f'text="{coin}\\n{roiP}\\n${pnl}", text_size = size.normal'
        f')'
        , 
        file=open(thisFileName_box_as, 'a')
         )
    counter_s += 1  





    #endregion for boxes 2of2 END ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


## # no need for sort again, just exactly backwards after it was sorted above
## tableDataWithRowNumbersAndRunningTotal.sort(key=lambda x: x[3], reverse=True) # -->reverse it after you get the runningTotal
# Reverse the list to get the latest trade and running total at the top
tableDataWithRowNumbersAndRunningTotal = tableDataWithRowNumbersAndRunningTotal[::-1]

# combine headers
print(tabulate(tableDataWithRowNumbersAndRunningTotal, headers=["#",] + headers + ["Running Total"], tablefmt="pipe"))

import datetime
print(f'thisSubAcct::{thisSubAcct} now::{datetime.datetime.now()}')

# WINNERS and GOTTA FIX---------------------------------------------------------
# list_gottaFix_sortUniques = sorted(list(set(list_gottaFix)))
# print(f'list_gottaFix_sortUniques::[{len(list_gottaFix_sortUniques)}]::{list_gottaFix_sortUniques}')
# print(f'list_winners::[{len(list_winners)}]::{list_winners}')
# print(", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in list_winners))

# watchlist all
# Extract the second column (coin names) from tableDataWithRowNumbersAndRunningTotal
watchlist = [row[1] for row in tableDataWithRowNumbersAndRunningTotal]
print(", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in watchlist))


# Write to CSV -------------
import csv
with open('D:\_\gitRepos\phoenixRisen\\ta\closedPNL\closedPNL_I_compact.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    headers=["#",] + headers                                 # tabulate's headers
    writer.writerow(headers)
    writer.writerows(tableDataWithRowNumbersAndRunningTotal) # tabulate's list of lists
print(f'ctrl-click: D:\_\gitRepos\phoenixRisen\\ta\closedPNL\closedPNL_I_compact.csv')
