#region: imports, api
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
import pandas as pd
from tabulate import tabulate
from decimal import Decimal

# Define global_posTotal at the top (initially 0)
global_posTotal = Decimal('0')  # Using Decimal for precision

thisSubAcct = 'five'
coin        = 'op' 
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
exchange      = fn_getExchangeForThisSubAcct(thisSubAcct)

params_fetchMyTrades = {
    'symbol': symbol_phemex,  # comment out for all (1of2) #||||||||||||||||||||||||||||||||
    'currency': 'USDT', 
    'ordType': '',  # see below for number
    'start': fn_epochIso('2024-03-25 12:59:59'), 
    # 'end': fn_epochIso('2024-03-25 12:59:59'), 
    'offset': 0, 
    'limit': 200, 
    'withCount': ''
}  # currency*, start*, end*, offset*, limit*
json_fetchMyTrades = exchange.fetch_my_trades(params=params_fetchMyTrades)
#endregion

print(f'len(json_fetchMyTrades):: {len(json_fetchMyTrades)}')

#region: just info key, which is phemex's--don't need/want ccxt's
list_justInfo = [infoKey['info'] for infoKey in json_fetchMyTrades]
#endregion

# Get unique symbols
coins_unique = list(set(trade['symbol'] for trade in list_justInfo))

for symbol in coins_unique:    
    # This coin's trades
    trades_thiscoin = [trade for trade in list_justInfo if trade['symbol'] == symbol]

    # Build table for tabulate
    tableDate = []
    for trade in trades_thiscoin:
        global global_posTotal  # Declare it as global to modify the outer variable
        
        symbol           = trade['symbol']
        size_ordered     = Decimal(trade['orderQtyRq'])
        size_filled      = Decimal(trade['execQtyRq'])
        buySell          = {'1': 'Buy the', '2': 'Sell the'}.get(trade['side'], 'error_side')
        shortLong        = {'1': 'Long', '2': 'Short', '3': 'Merged'}.get(trade['posSide'], 'error_posSide') 
        createdAt        = trade['createdAt']
        pos_openedClosed = 'open closed?'
        pos_status       = 'status?'
        neededToFill     = Decimal('7432')  # Placeholder; adjust logic if needed

        # OPEN SHORT: Sell-the-Short or Buy-the-Long (opening a position)
        if (buySell == 'Sell the' and shortLong == 'Short') or (buySell == 'Buy the' and shortLong == 'Long'):
            pos_openedClosed = 'opened'
            if size_ordered == size_filled:
                pos_openedClosed = 'opened fully (+ ok)'
                neededToFill     = Decimal('0')
                pos_status       = 'waiting for buy-the-short to complete pos (but you can still add by selling more)'
                global_posTotal  += size_filled  # Add to global total
            else:
                pos_openedClosed = 'opened partially'
                neededToFill     = size_ordered - size_filled
                pos_status       = f'waiting on {neededToFill} more to finish opening fully'
                global_posTotal  += size_filled  # Add only filled amount

        # CLOSE SHORT: Buy-the-Short or Sell-the-Long (closing a position)
        elif (buySell == 'Buy the' and shortLong == 'Short') or (buySell == 'Sell the' and shortLong == 'Long'):
            if size_ordered == size_filled:
                pos_openedClosed = 'closed'
                neededToFill     = Decimal('0')
                pos_status       = 'ARCHIVED pos; waiting on new pos to open'
                global_posTotal  -= size_filled  # Subtract from global total
            else:
                pos_openedClosed = 'STILL open'
                neededToFill     = global_posTotal - size_filled
                pos_status       = f'waiting on {neededToFill} to finish closing'
                global_posTotal  -= size_filled  # Subtract only filled amount

        else:
            pos_openedClosed = f'{buySell} {shortLong}'
            pos_status       = 'girls, what just happened?'
        
        tableDate.append([
            symbol,          
            createdAt,             
            buySell,
            shortLong,
            size_ordered,
            size_filled,            
            global_posTotal,  # Now reflects cumulative total
            pos_openedClosed,
            pos_status      
        ])
    
    headers = [
        "coin", 
        'spaceTime',        
        "buySell", 
        "posSide",
        "s_order", 
        "s_fill",         
        "global_posTotal", 
        "pos_openedClosed", 
        "pos_status"
    ]

    print(tabulate(tableDate, headers, tablefmt="pipe"))