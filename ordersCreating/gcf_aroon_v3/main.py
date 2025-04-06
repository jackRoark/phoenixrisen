# now this is main.py from ordersCreating\manual\buyStop_6vars.py
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import datetime
from datetime import timezone
# from google.cloud import storage
# import json
from google.cloud import firestore
db = firestore.Client()
import random
global messages # so that it's accessible in counter transaction

def fn_orderCreate_response(request):
    messages = '$$$ gcf start--vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv\n'
    # tradingview vars `````````````````````````````````````````````````````````````````````````````````````````````````
    jsonFromTV = request.get_json()   
    tv_ticker       =             jsonFromTV.get("ticker")  
    tv_timeBarClose =             jsonFromTV.get("thisTimeBarClose")  
    tv_side         =             jsonFromTV.get("side")  
    # tv_close        = round(float(jsonFromTV.get("close")), 6) 
    # tv_exit         = round(float(jsonFromTV.get("exit")), 6)
    # tv_tp           = round(float(jsonFromTV.get("tp")), 6)
    # tv_sl           = round(float(jsonFromTV.get("sl")), 6)

    # counterFirestore (ordersCreating\gcf_counterFirestore\main.py)````````````````````````````````````````````````````
    timeName = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]
    
    symbol_phemex = fn_phemexSymbolFromTVsymbol(tv_ticker)
    dict_new    = {'side': tv_side, 'coin': symbol_phemex}
    list_toSend = []

    
    # check if the coin exists in coins_prefered
    prefered_ref  = db.collection('preferedAvoid').document('prefered')
    dict_prefered = prefered_ref.get().to_dict() or {}
    newCoinExistsInPrefered = dict_new['coin'] in dict_prefered['coins_prefered']
    # if so, new order will be created because list_toSend is > 0
    # no counter increment because it's getting used as a single, right now--not needed
    if newCoinExistsInPrefered:
        # separate spaceTime for prefered, in case other, non-prefered come in
        timeName += 'p' # p for prefered, not p.m.
        list_toSend = [dict_new]        
        # count doesn't get set if prefered mode so just hard set it here for if/elif/else block
        count = 0
        messages += f'$$$ {timeName} prefered if/else--found in prefered::{dict_new["coin"]}\n'
        messages += f'$$$ {timeName} prefered if/else--no count increment, count::{count}\n'
    else:        
        messages += f'$$$ {timeName} prefered if/else--not prefered, count will increment\n'
        

        # counter increment````````vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
        counter_ref = db.collection('counters').document(timeName)

        global messages_local
        @firestore.transactional
        def safe_increment_counter(transaction, counter_ref):
            messages_local  = '$$$ counter--safe_increment_counter()--initialize messages_local\n'
            # Append to messages within the transaction
            messages_local += '$$$ counter--safe_increment_counter()--entering transaction\n'
            # This ensures the document exists and we get the current count atomically
            snapshot = counter_ref.get(transaction=transaction)
            if not snapshot.exists:
                # Initialize if doesn't exist
                transaction.set(counter_ref, {'count': 1})
                messages_local += f'$$$ counter--snapshot.exists if/else--no, count set to 1\n'
            else:
                # Atomically increment if exists
                transaction.set(counter_ref, {'count': firestore.Increment(1)}, merge=True)
                messages_local += f'$$$ counter--snapshot.exists if/else--yes, count incremented\n'
            return messages_local

        # Initialize transaction
        transaction = db.transaction()
        try:
            messages_local = safe_increment_counter(transaction, counter_ref)
            doc = counter_ref.get()
            count = doc.to_dict().get('count', 7432)  # Default to 7432 if somehow missing
            if count == 7432: 
                messages += f'$$$ counter--transaction try/except--FAIL::{count}\n'
            messages     += messages_local
            messages     += f'$$$ counter--transaction try/except--count::{count}\n'
        except Exception as e:
            messages += f'$$$ counter--transaction try/except--fail::{e}\n'
            messages += f'$$$ counter--transaction try/except--fail::setting count to 0\n'
            count = 0

        # counter increment end```````^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^



        
    # insert spaceTime for coin/sides (create if doesn't exist, add either way, ignore if already there)
    doc_ref = db.collection('orderDicts').document(timeName)
    # insert coinSide in above spaceTime
    docRef_list_primary.set({'data': firestore.ArrayUnion([dict_new])}, merge=True)

    messages = (messages + f'$$$ after newCoinExistsInPrefered--symbol_phemex::{symbol_phemex}\n'
                           f'$$$ after newCoinExistsInPrefered--tv_side::::::::{tv_side}\n'
                           f'$$$ after newCoinExistsInPrefered--count::::::::::{count} so fars\n'
    )
    # only need to get() dict of orders if exactly 7-------also prefered/avoid--
    # if len(list_toSend) != 0 because of prefered, this entire if-block will be skipped
    if count == 7:
        # send 7-order dict
        dict_orders = doc_ref.get().to_dict()
        list_toSend = dict_orders['data']
        # inserting scratch_dict_prefered.py here```````````````````````````````
        dict_15       = list_toSend
        prefered_ref  = db.collection('preferedAvoid').document('prefered')
        avoid_ref     = db.collection('preferedAvoid').document('avoid')
        dict_prefered = prefered_ref.get().to_dict() or {}
        dict_avoid    = avoid_ref.get().to_dict() or {}
        # Extract coin lists
        coins_prefered = set(dict_prefered['coins_prefered'])  # Set for O(1) lookup
        coins_avoid    = set(dict_avoid['coins_avoid'])        # Set for O(1) lookup
        coins_15       = {d['coin'] for d in dict_15}          # Set of coins in dict_15
        messages = (messages + f'$$$ count == 7--coins_prefered [{len(coins_prefered)}]::{coins_prefered}\n'
                               f'$$$ count == 7--coins_avoid [{len(coins_avoid)}]::{coins_avoid}\n'
                               f'$$$ count == 7--coins_15 [{len(coins_15)}]::{coins_15}\n'
        )
        # Step 1: Filter dict_15 for preferred coins that are in coins_15 and not in coins_avoid
        filtered_dict_prefered = [d for d in dict_15 if d['coin'] in coins_prefered and d['coin'] not in coins_avoid]
        # Step 2: Initialize dict_orders
        dict_orders = filtered_dict_prefered.copy()
        # Step 3: Calculate how many more entries are needed
        n = 50 - len(dict_orders) if len(dict_orders) < 50 else 0
        # Step 4: Add n random entries from dict_15
        if n > 0:
            coins_orders = {d['coin'] for d in dict_orders}
            available_entries = [d for d in dict_15 if d['coin'] not in coins_avoid and d['coin'] not in coins_orders]
            if len(available_entries) < n:
                # messages = messages +  (f'$$$ count == 7 available_entries (coins_avoid removed):: {len(available_entries)} (and is still under {n})\n')
                dict_orders.extend(available_entries)
            else:
                dict_orders.extend(random.sample(available_entries, n))
        list_toSend = dict_orders
        rejected_coins = [d['coin'] for d in dict_15 if d['coin'] not in [o['coin'] for o in list_toSend]]
        messages = (messages + f'$$$ count == 7--rejected_coins [{len(rejected_coins)}]::{rejected_coins}\n'
                               f'$$$ count == 7--new list_toSend [{len(list_toSend)}]::{list_toSend}\n'
                    )
        # END inserting scratch_dict_prefered.py here```````````````````````````
    elif count < 7 and len(list_toSend) == 0:

        # # just for debug right now--don't get in production    
        list_toSend_HOLDING = doc_ref.get().to_dict()['data']    

        # send nothing, wait
        messages = (messages + f'$$$ count < 7--list_toSend_HOLDING [{len(list_toSend_HOLDING)}]::{list_toSend_HOLDING}\n'
        )
    elif count > 7 and count <= 50: 
        # send additional single-order dict in list
        list_toSend = [dict_new]
        messages = (messages +  f'$$$ count > 7--list_toSend:::::::::::::{list_toSend}\n'
                    )
        # but first let's make sure it's not in avoid
        # Filter list_toSend for coins that are not in coins_avoid
        avoid_ref     = db.collection('preferedAvoid').document('avoid')
        dict_avoid    = avoid_ref.get().to_dict() or {}
        set_coins_avoid = set(dict_avoid['coins_avoid']) # Set for O(1) lookup
        list_toSend_noBadCoins = [d for d in list_toSend if d['coin'] not in set_coins_avoid]
        list_toSend = list_toSend_noBadCoins.copy()
        messages = (messages +  f'$$$ count > 7--set_coins_avoid:::::::::{set_coins_avoid}\n'
                                f'$$$ count > 7--list_toSend_noBadCoins::{list_toSend_noBadCoins}\n'
        )
    else:
        messages += f'$$$ skipping 7 loop--because coin was found in prefered...\n' 
        messages += f'$$$ skipping 7 loop--...or count > 50, count::{count}\n'
        messages += f'$$$ skipping 7 loop--list_toSend::{list_toSend}\n'
    
    messages += f'$$$ just after 7 loop list_toSend len::{len(list_toSend)}\n'

    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ PLACE ORDER LOOP $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    for orderDict in list_toSend:
        tv_side       = orderDict["side"]
        processedCoin = orderDict["coin"] # already went through fn_phemexSymbolFromTVsymbol before put in dict
        thisSubAcct      = 'sieben'
        percentOfAccount = 0.03 * (2 if newCoinExistsInPrefered else 1)

        #region: do opposite?
        doOpposite = False
        if doOpposite:
            if tv_side == 'long':
                tv_side = 'short'
            else:
                tv_side = 'long'
        #endregion

        # coin = coin.replace("USDT.P", "").replace("PHEMEX:", "")
        # symbol_phemex = fn_phemexSymbolFromTVsymbol(coin) # moved into this loop-->why?-->so you can pass whatever in the tuple
        # coin is coming in processed already from firestore
        symbol_phemex = processedCoin
        tv_close      = fn_markPrice(symbol_phemex)['markPrice']
        
        tv_strat = 'counterTxt'
        signalID = processedCoin.replace('USDT', '') + "_" + tv_timeBarClose.replace(".", "").replace(" ", "-").replace(":", "")[2:-2] + "_" + \
                    thisSubAcct + "_" + tv_strat + "_" + \
                    str(datetime.datetime.now(timezone.utc).timestamp())
        messages = (messages + f'$$$ just inside PLACE ORDER LOOP signalID::{signalID}\n'
                               # f'tv_side::::{tv_side }\n'
                               f'$$$ tv_close::::::::::{tv_close}\n'
                               # f'tv_exit:::::::::::{tv_exit }\n'
                               # f'tv_sl:::::::::::::{tv_sl   }\n'
                               # f'tv_tp:::::::::::::{tv_tp   }\n'
                               f'$$$ percentOfAccount::{percentOfAccount}\n'
        )

        # the gates (tv_side will determine if order goes through)======================================================

        #region: not accepting long or not accepting shorts---------------------------------------
        dict_acceptingLongsShorts = db.collection('booleans').document('acceptingLongsShorts').get().to_dict()
        accepting_longs  = dict_acceptingLongsShorts.get("acceptingLong" , False)  # Default to False if missing
        accepting_shorts = dict_acceptingLongsShorts.get("acceptingShort", False)  # Default to False if missing
        if not accepting_longs and tv_side == 'long':
            tv_side = 'no_longs_today'
        elif not accepting_shorts and tv_side == 'short':
            tv_side = 'no_shorts_today '
        messages = (messages + f'$$$ just inside PLACE ORDER LOOP accepting_longs:::{accepting_longs}\n'
                               f'$$$ just inside PLACE ORDER LOOP accepting_shorts::{accepting_shorts}\n'
                               f'$$$ just inside PLACE ORDER LOOP new tv_side:::::::{tv_side}\n')
        #endregion

        #region: don't open additional position if one already exists----------------------
        # (moot with counterTxt--not if it's not closed by next immediate timeframe)
        ##if tv_side == 'long' or tv_side == 'short':
        ##    b_positionAlreadyOpen = fn_positionAlreadyOpen(symbol_phemex, thisSubAcct) 
        ##    if b_positionAlreadyOpen: 
        ##        tv_side = 'positionAlreadyOpen'
        ##    messages = (messages + f'b_positionAlreadyOpen:::{b_positionAlreadyOpen}\n'
        ##                           f'tv_side:::::::::::::::::{tv_side}\n')
        #endregion

        # can't open order without enough funds (and amount sent in order)------------------
        if tv_side == 'long' or tv_side == 'short':
            int_amountContracts = fn_contractQty(symbol_phemex, tv_close, percentOfAccount, thisSubAcct)
            if int_amountContracts <= 0: # off switch
                tv_side = 'amountContracts <= 0'
            messages = (messages + f'$$$ just inside PLACE ORDER LOOP int_amountContracts::{int_amountContracts}\n'
                                   f'$$$ just inside PLACE ORDER LOOP tv_side::::::::::::::{tv_side}\n')

        # only if we're going through with the order do we you get/set the following-------
        if tv_side == 'long' or tv_side == 'short':
            # remember that the tp/sl are reversded because of how highest v1 was set up-->fuck that,
            # let just do it right https://shorturl.at/bcTi1
            priceSell_sl = tv_close * 1.0200 # $1.020	2.00%	sell - sl - highest
            priceBuy_tp  = tv_close * 1.0060 # $1.006	0.60%	buy  - tp - high
            priceSell_tp = tv_close * 0.9940 # $0.994 -0.60%	sell - tp - low
            priceBuy_sl  = tv_close * 0.9800 # $0.980 -2.00%	buy  - sl - lowest

            messages = (messages + f'$$$ just inside PLACE ORDER LOOP priceSell_tp::{priceSell_tp}\n'
                                   f'$$$ just inside PLACE ORDER LOOP priceSell_sl::{priceSell_sl}\n'
                                   f'$$$ just inside PLACE ORDER LOOP priceBuy_tp:::{priceBuy_tp }\n'
                                   f'$$$ just inside PLACE ORDER LOOP priceBuy_sl:::{priceBuy_sl }\n'
            )
            #region: exchange, 1.) hedge, 2.) lev 
            exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

            # 1.) oneway/hedged-------------------------------------------------------------
            this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
            messages = messages + f'$$$ just inside PLACE ORDER LOOP this_setPositionModeResponse::{this_setPositionModeResponse}\n'

            # 2.) leverage (cross and max leverage)-----------------------------------------
            # params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2 # for oneway
            params = {'hedged': True}
            setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
            messages = messages + f'$$$ just inside PLACE ORDER LOOP fn_maxLeverage::{setThisLev}\n'
            this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
            messages = messages + f'$$$ just inside PLACE ORDER LOOP this_setLeverageResponse::{this_setLeverageResponse}\n'
            #endregion

        # 3.) the long================================entry long==============================================long entry
        if tv_side == 'long':
            type   = "Market"
            side   =  "Buy"
            amount = int_amountContracts
            price  = None
            params = {
                'posSide': 'Long',
                'stopLoss': {'triggerPrice': priceBuy_sl},
                'clOrdID': 'Le ' + signalID # long entry
            }
            b_entrySuccessful = False
            try:
                thisBuyResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                # messages = messages + f'\nlong_response::{thisBuyResponse}\n'
                ordStatus  = thisBuyResponse['info']['ordStatus']
                orderType  = thisBuyResponse['info']['orderType']
                side       = thisBuyResponse['info']['side']
                orderQtyRq = thisBuyResponse['info']['orderQtyRq']
                stopLossRp = thisBuyResponse['info']['stopLossRp']
                # use fetchMyTrades for execPriceRp 
                messages = (messages + f'$$$ long_ordStatus:::{ordStatus }\n'
                                       f'$$$ long_orderType:::{orderType }\n'
                                       f'$$$ long_side::::::::{side      }\n'
                                       f'$$$ long_orderQtyRq::{orderQtyRq}\n'
                                       f'$$$ long_stopLossRp::{stopLossRp}\n'
                                       )
                if ordStatus != 'Suspended':
                    b_entrySuccessful = True
            except Exception as e:
                thisErrorMessage = str(e)
                messages = messages + f'$$$ long_ERROR_quit::{thisErrorMessage}\n'
            # `````````````````````````````````````````tp long`````````````````````````````````````````````long tp limit
            type   = "Limit"
            side   =  "Sell"
            amount = int_amountContracts
            price  = priceBuy_tp
            params = {
                'posSide': 'Long',
                'clOrdID': "Lt " + signalID, # long tp
                "triggerType": "ByLastPrice", 
                'closeOnTrigger': True
            }
            if b_entrySuccessful == True:
                try:
                    thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                    # messages = messages + f'$$$ long_tp_response::{thisOrderResponse}\n'
                    orderType  = thisOrderResponse['info']['orderType']
                    side       = thisOrderResponse['info']['side']
                    orderQtyRq = thisOrderResponse['info']['orderQtyRq']
                    priceRp    = thisOrderResponse['info']['priceRp']
                    messages = (messages + f'$$$ long_tp_orderType:::{orderType}\n'
                                           f'$$$ long_tp_side::::::::{side}\n'
                                           f'$$$ long_tp_orderQtyRq::{orderQtyRq}\n'
                                           f'$$$ long_tp_priceRp:::::{priceRp}\n'
                                           )
                except Exception as e:
                    thisErrorMessage = str(e)
                    messages = messages + f'$$$ long_tp_ERROR::{thisErrorMessage}\n'
        # 4.) the short==============================entry short=============================================short entry
        elif tv_side == 'short':
            type   = "Market"
            side   =  "Sell"
            amount = int_amountContracts
            price  = None
            params = {
                'posSide': 'Short',
                'stopLoss': {'triggerPrice': priceSell_sl},
                'clOrdID': 'Se ' + signalID # short entry
            }
            b_entrySuccessful = False
            try:
                thisSellResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                # messages = messages + f'\nshort_response::{thisSellResponse}\n'
                ordStatus  = thisSellResponse['info']['ordStatus']
                orderType  = thisSellResponse['info']['orderType']
                side       = thisSellResponse['info']['side']
                orderQtyRq = thisSellResponse['info']['orderQtyRq']
                stopLossRp = thisSellResponse['info']['stopLossRp']
                messages = (messages + f'$$$ short_ordStatus:::{ordStatus }\n'
                                       f'$$$ short_orderType:::{orderType }\n'
                                       f'$$$ short_side::::::::{side      }\n'
                                       f'$$$ short_orderQtyRq::{orderQtyRq}\n'
                                       f'$$$ short_stopLossRp::{stopLossRp}\n'
                                       )
                if ordStatus != 'Suspended':
                    b_entrySuccessful = True
            except Exception as e:
                thisErrorMessage = str(e)
                messages = messages + f'short_ERROR::{thisErrorMessage}\n'
            # ```````````````````````````````````````tp short`````````````````````````````````````````````short tp limit
            type   = "Limit"
            side   =  "Buy"
            amount = int_amountContracts
            price  = priceSell_tp
            params = {
                'posSide': 'Short',
                'clOrdID': "St " + signalID, # short tp
                "triggerType": "ByLastPrice", 
                'closeOnTrigger': True
            }
            if b_entrySuccessful == True:
                try:
                    thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                    # messages = messages + f'short_tp_response::{thisOrderResponse}\n'
                    orderType  = thisOrderResponse['info']['orderType']
                    side       = thisOrderResponse['info']['side']
                    orderQtyRq = thisOrderResponse['info']['orderQtyRq']
                    priceRp    = thisOrderResponse['info']['priceRp']
                    messages = (messages + f'$$$ short_tp_orderType:::{orderType}\n'
                                           f'$$$ short_tp_side::::::::{side}\n'
                                           f'$$$ short_tp_orderQtyRq::{orderQtyRq}\n'
                                           f'$$$ short_tp_priceRp:::::{priceRp}\n'
                                           )
                except Exception as e:
                    thisErrorMessage = str(e)
                    messages = messages + f'short_tp_ERROR::{thisErrorMessage}\n'
        # no order creation-------------------------------------------------------------
        else:
            messages = messages + f'$$$ no order creation\n'
    print(messages)
    # after tuple loop, end fn
    return messages
