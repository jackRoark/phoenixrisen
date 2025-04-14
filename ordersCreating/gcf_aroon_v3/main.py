from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import functions_framework
from google.cloud import firestore

db = firestore.Client()

# 3.) PLACE ORDER LOOP==========================================================
def trigger_operation(list_toSend, messages, percentOfAccount=0.03, preferedIncoming=False):   
    if '$$2 count < 7' in messages or '$$2 count > 30' in messages:
        messages += '$$3 end of the line--NO ORDER CREATOIN^^^^^^^^^^^^^^^^^^^^^^^'
        print(messages)
        return
    # this is the only fn that receives messages, so the ones that send them 
    # shouldn't print them
    messages = messages
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ PLACE ORDER LOOP $$$$$$$$$$$$$$$$$$
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    for orderDict in list_toSend:
        tv_side       = orderDict["side"]
        processedCoin = orderDict["coin"] # already went through fn_phemexSymbolFromTVsymbol before put in dict
        thisSubAcct   = 'gift'
        
        symbol_phemex = processedCoin
        tv_close      = fn_markPrice(symbol_phemex)['markPrice']

        messages += f'$$3 just inside PLACE ORDER LOOP thisSubAcct:::::::{thisSubAcct}\n'
        messages += f'$$3 just inside PLACE ORDER LOOP coin::::::::::::::{processedCoin}\n'
        messages += f'$$3 just inside PLACE ORDER LOOP side::::::::::::::{tv_side}\n'
        messages += f'$$3 just inside PLACE ORDER LOOP makr::::::::::::::{tv_close}\n'
        messages += f'$$3 just inside PLACE ORDER LOOP percentOfAccount::{percentOfAccount}\n'

        # the gates (tv_side will determine if order goes through)======================================================

        #region: not accepting long or not accepting shorts---------------------------------------
        dict_acceptingLongsShorts = db.collection('booleans').document('acceptingLongsShorts').get().to_dict()
        accepting_longs        = dict_acceptingLongsShorts.get("acceptingLong"        )
        accepting_shorts       = dict_acceptingLongsShorts.get("acceptingShort"       )
        accepting_preferedOnly = dict_acceptingLongsShorts.get("acceptingPreferedOnly")
        
        if accepting_preferedOnly and preferedIncoming:
            accepting_longs  == True
            accepting_shorts == True
        else:
            if not accepting_longs and tv_side == 'long':
                tv_side = 'no_longs_today'
            elif not accepting_shorts and tv_side == 'short':
                tv_side = 'no_shorts_today '
        
        messages = (messages + f'$$3 just inside PLACE ORDER LOOP preferedIncoming::::::::{preferedIncoming}\n'
                               f'$$3 just inside PLACE ORDER LOOP accepting_preferedOnly::{accepting_preferedOnly}\n'
                               f'$$3 just inside PLACE ORDER LOOP accepting_longs:::::::::{accepting_longs}\n'
                               f'$$3 just inside PLACE ORDER LOOP accepting_shorts::::::::{accepting_shorts}\n'
                               f'$$3 just inside PLACE ORDER LOOP NEW tv_side:::::::::::::{tv_side}\n')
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
            messages += f'$$3 just inside PLACE ORDER LOOP int_amountContracts::{int_amountContracts}\n'

        # only if we're going through with the order do we you get/set the following-------
        if tv_side == 'long' or tv_side == 'short':
            # remember that the tp/sl are reversded because of how highest v1 was set up-->fuck that,
            # let just do it right https://shorturl.at/bcTi1
            priceSell_sl = tv_close * 1.0200 # $1.020	2.00%	sell - sl - highest
            priceBuy_tp  = tv_close * 1.0060 # $1.006	0.60%	buy  - tp - high
            priceSell_tp = tv_close * 0.9940 # $0.994 -0.60%	sell - tp - low
            priceBuy_sl  = tv_close * 0.9800 # $0.980 -2.00%	buy  - sl - lowest

            # messages += f'$$3 just inside PLACE ORDER LOOP priceSell_tp::{priceSell_tp}\n'
            # messages += f'$$3 just inside PLACE ORDER LOOP priceSell_sl::{priceSell_sl}\n'
            # messages += f'$$3 just inside PLACE ORDER LOOP priceBuy_tp:::{priceBuy_tp }\n'
            # messages += f'$$3 just inside PLACE ORDER LOOP priceBuy_sl:::{priceBuy_sl }\n'
            
            #region: exchange, 1.) hedge, 2.) lev 
            exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

            # 1.) oneway/hedged-------------------------------------------------------------
            this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
            # messages = messages + f'$$3 just inside PLACE ORDER LOOP this_setPositionModeResponse::{this_setPositionModeResponse}\n'

            # 2.) leverage (cross and max leverage)-----------------------------------------
            # params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2 # for oneway
            params = {'hedged': True}
            setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
            # messages = messages + f'$$3 just inside PLACE ORDER LOOP fn_maxLeverage::{setThisLev}\n'
            this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
            # messages = messages + f'$$3 just inside PLACE ORDER LOOP this_setLeverageResponse::{this_setLeverageResponse}\n'
            #endregion

        # 3.) the long================================entry long==============================================long entry
        if tv_side == 'long':
            type   = "Market"
            side   =  "Buy"
            amount = int_amountContracts
            price  = None
            params = {
                'posSide': 'Long',
                'stopLoss': {'triggerPrice': priceBuy_sl}
                # ,
                # 'clOrdID': 'Le ' + signalID # long entry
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
                messages = (messages + f'$$3 long_ordStatus:::{ordStatus }\n'
                                       f'$$3 long_orderType:::{orderType }\n'
                                       f'$$3 long_side::::::::{side      }\n'
                                       f'$$3 long_orderQtyRq::{orderQtyRq}\n'
                                       f'$$3 long_stopLossRp::{stopLossRp}\n'
                                       )
                if ordStatus != 'Suspended':
                    b_entrySuccessful = True
            except Exception as e:
                thisErrorMessage = str(e)
                messages = messages + f'$$3 long_ERROR_quit::{thisErrorMessage}\n'
            # `````````````````````````````````````````tp long`````````````````````````````````````````````long tp limit
            type   = "Limit"
            side   =  "Sell"
            amount = int_amountContracts
            price  = priceBuy_tp
            params = {
                'posSide': 'Long',
                # 'clOrdID': "Lt " + signalID, # long tp
                "triggerType": "ByLastPrice", 
                'closeOnTrigger': True
            }
            if b_entrySuccessful == True:
                try:
                    thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                    # messages = messages + f'$$s long_tp_response::{thisOrderResponse}\n'
                    orderType  = thisOrderResponse['info']['orderType']
                    side       = thisOrderResponse['info']['side']
                    orderQtyRq = thisOrderResponse['info']['orderQtyRq']
                    priceRp    = thisOrderResponse['info']['priceRp']
                    messages = (messages + f'$$3 long_tp_orderType:::{orderType}\n'
                                           f'$$3 long_tp_side::::::::{side}\n'
                                           f'$$3 long_tp_orderQtyRq::{orderQtyRq}\n'
                                           f'$$3 long_tp_priceRp:::::{priceRp}\n'
                                           )
                except Exception as e:
                    thisErrorMessage = str(e)
                    messages = messages + f'$$3 long_tp_ERROR::{thisErrorMessage}\n'
        # 4.) the short==============================entry short=============================================short entry
        elif tv_side == 'short':
            type   = "Market"
            side   =  "Sell"
            amount = int_amountContracts
            price  = None
            params = {
                'posSide': 'Short',
                'stopLoss': {'triggerPrice': priceSell_sl}
                # ,
                # 'clOrdID': 'Se ' + signalID # short entry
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
                messages = (messages + f'$$3 short_ordStatus:::{ordStatus }\n'
                                       f'$$3 short_orderType:::{orderType }\n'
                                       f'$$3 short_side::::::::{side      }\n'
                                       f'$$3 short_orderQtyRq::{orderQtyRq}\n'
                                       f'$$3 short_stopLossRp::{stopLossRp}\n'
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
                # 'clOrdID': "St " + signalID, # short tp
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
                    messages = (messages + f'$$3 short_tp_orderType:::{orderType}\n'
                                           f'$$3 short_tp_side::::::::{side}\n'
                                           f'$$3 short_tp_orderQtyRq::{orderQtyRq}\n'
                                           f'$$3 short_tp_priceRp:::::{priceRp}\n'
                                           )
                except Exception as e:
                    thisErrorMessage = str(e)
                    messages = messages + f'short_tp_ERROR::{thisErrorMessage}\n'
        # no order creation-------------------------------------------------------------
        else:
            messages = messages + f'$$3 no order creation^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n'
    messages += '$$3 end of the line--^^^^after the order loop^^^^^^^^^^^^^^^^^^^^^^^^^^'

    print(messages)


# 2a.) UPDATE p list only, for prefered===========================================
def handle_secondary_list_update(docRef_list_prefered, dict_new):
    try:
        docRef_list_prefered.set({'data': firestore.ArrayUnion([dict_new])}, merge=True)
        messages = f'$$2a prefered update--success\n'
    except Exception as e:
        messages = f'$$2a prefered update--fail::{e}\n'
    messages += '$$2a end of the line--^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^'
    print(messages)

# 2.) UPDATE counter+list=======================================================
# infamous count-7 block; wait, or send to PLACE ORDER LOOP
def handle_counter_and_primary_list_update(db: firestore.Client, 
                     docRef_counter: firestore.DocumentReference, docRef_list_primary: firestore.DocumentReference, 
                     dict_new: any, ) -> int:
    try:
        transaction = db.transaction()

        @firestore.transactional
        def update_in_transaction( transaction: firestore.Transaction, docRef_counter: firestore.DocumentReference, docRef_list_primary: firestore.DocumentReference, dict_new: any, ) -> int:
            # Read both documents before writing
            snap_counter      = docRef_counter.get(transaction=transaction)
            snap_list_primary = docRef_list_primary.get(transaction=transaction)

            # Get initial counter value
            if snap_counter.exists:
                count = snap_counter.get('count') or 0
            else:
                count = 0
            new_count = count + 1
            
            # Append to list (creates the list if it doesn't exist)
            transaction.set( docRef_list_primary, {'data': firestore.ArrayUnion([dict_new])}, merge=True, )

            # Increment counter (creates the counter if it doesn't exist)
            transaction.set(docRef_counter, {'count': firestore.Increment(1)}, merge=True)

            # if finally 7, send accumulated list; if > 7, send single dict in list
            if new_count == 7:
                list_data = snap_list_primary.get('data') 
                trigger_operation(list_data , f'$$2 count == 7\n')
            elif new_count > 7 and new_count <= 30:
                trigger_operation([dict_new], f'$$2 count > 7 ({new_count})\n')
            elif new_count < 7:
                trigger_operation([dict_new], f'$$2 count < 7 ({new_count})\n')
            elif new_count > 30:
                trigger_operation([dict_new], f'$$2 count > 30 ({new_count})\n')
            # else: nothing
            # return '2.)'

        update_in_transaction(transaction, docRef_counter, docRef_list_primary, dict_new)

    except Exception as e:
        print(f"$$2 Transaction failed1: {e}")
        print(f"$$2 Transaction failed2: {dict_new}")
        return -1  # Indicate failure with a sentinel value

# 1.) ENTRANCE get params, build timeName=======================================
# check prefered; if not, send to counter+list(primary) update
#                 if yes, send to prefered list(secondary)-only update
# @functions_framework.cloud_event # ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||uncomment in production
def fn_orderCreate_response(request):
    messages = '$$1 gcf start--vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv\n'
    # tradingview vars 
    jsonFromTV = request.get_json()   
    tv_ticker       = jsonFromTV.get("ticker")  
    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  
    tv_side         = jsonFromTV.get("side")  
    # built vars
    timeName      = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]
    symbol_phemex = fn_phemexSymbolFromTVsymbol(tv_ticker)
    dict_new      = {'side': tv_side, 'coin': symbol_phemex}
    list_toSend   = [dict_new]
    messages += f'$$1 {timeName} {dict_new["coin"]}\n'

     # check if the coin exists in prefered to send to corresponding next step
    prefered_ref  = db.collection('preferedAvoid').document('prefered')
    dict_prefered = prefered_ref.get().to_dict() or {}
    newCoinExistsInPrefered = dict_new['coin'] in dict_prefered['coins_prefered']
    
    if newCoinExistsInPrefered:
        # separate different spaceTime for prefered, in case other, non-prefered come in
        timeName += 'p' # p for prefered, not p.m.
        docRef_list_prefered = db.collection('orderDicts').document(timeName)
        percentOfAccount = 0.03 * 2 # * (2 if newCoinExistsInPrefered else 1)
        
        messages += f'$$1 {timeName} prefered if/else--found in prefered::{dict_new["coin"]}\n'
        messages += f'$$1 {timeName} prefered if/else--no count increment\n'
        # print(messages)
        # messages = '$$1 from newCoinExistsInPrefered'
        # place order now...(send list_toSend mit single dict)
        trigger_operation(list_toSend, messages, percentOfAccount, preferedIncoming=True)
        # ...then add to prefered list (send single dict)
        handle_secondary_list_update(docRef_list_prefered, dict_new)
    else:
        messages += f'$$1 {timeName} prefered if/else--not prefered, count will increment::{dict_new["coin"]}'
        print(messages)
        docRef_counter      = db.collection('counters').document(timeName)
        docRef_list_primary = db.collection('orderDicts').document(timeName)
        handle_counter_and_primary_list_update(db, docRef_counter, docRef_list_primary, dict_new)
    
    return '1.)'