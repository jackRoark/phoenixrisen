# Initialize the global variable at the top of your script/module
global_posTotal = 0

# Your existing code...

for symbol in coins_unique:    
    # this coin's trades
    trades_thiscoin = [trade for trade in list_justInfo if trade['symbol'] == symbol]

    # Reset global_posTotal for each coin (if needed)
    global_posTotal = 0

    # begin building position
    tableDate = []
    for trade in trades_thiscoin:
        symbol           = trade['symbol']
        size_ordered     = Decimal(trade['orderQtyRq'])
        size_filled      = Decimal(trade['execQtyRq'])
        buySell          = {'1': 'Buy the', '2': 'Sell the'}.get(trade['side'], 'error_side')
        shortLong        = {'1': 'Long', '2': 'Short', '3': 'Merged'}.get(trade['posSide'], 'error_posSide') 
        createdAt        = trade['createdAt']
        pos_openedClosed = 'open closed?'
        pos_status       = 'status?'
        neededToFill     = 7432
        
        # OPEN SHORT: if sell-the-short or buy-the-long (opening a pos)
        if (buySell == 'Sell the' and shortLong == 'Short') or (buySell=='Buy the' and shortLong == 'Long'):
            pos_openedClosed = 'opened'
            global global_posTotal  # Declare that we're using the global variable
            if size_ordered == size_filled:
                pos_openedClosed = 'opened fully (+ ok)'
                neededToFill     = 0
                pos_status       = 'waiting for buy-the-short to complete pos (but you can still add by selling more)'
                global_posTotal  = global_posTotal + size_ordered
            else:
                pos_openedClosed = 'opened partially'
                neededToFill     = size_ordered - size_filled
                pos_status       = f'waiting on {neededToFill} more to finish opening fully'
                global_posTotal  = global_posTotal + size_filled
                
        # CLOSE SHORT: if buy-the-short or sell-the-long (closing a pos)
        elif (buySell == 'Buy the' and shortLong == 'Short') or (buySell=='Sell the' and shortLong == 'Long'):
            global global_posTotal  # Declare that we're using the global variable
            if size_ordered == size_filled:
                pos_openedClosed = 'closed'
                neededToFill     = 0
                pos_status       = 'ARCHIVED pos; waiting on new pos to open'
                global_posTotal  = global_posTotal - size_filled
            else:
                pos_openedClosed = 'STILL open'
                neededToFill     = global_posTotal - size_filled
                pos_status       = f'waiting on {neededToFill} to finish closing'
                global_posTotal  = global_posTotal - size_filled

        else:
            pos_openedClosed = f'{buySell} {shortLong}'
            pos_status = 'girls, what just happened?'
        
        tableDate.append([
            symbol,          
            createdAt       ,             
            buySell         ,
            shortLong       ,
            size_ordered    ,
            size_filled     ,            
            global_posTotal,
            pos_openedClosed,
            pos_status      
            ])
        
    headers=[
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