# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# main.py in gcf--place-order-loop
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
from google.cloud import firestore
db = firestore.Client()
import json 
from decimal import Decimal
import time
messages =  f'$$--fn_placeOrderLoop::====================================================================================\n'

# https://chatgpt.com/g/g-cKXjWStaE-python/c/683261de-d62c-8002-8fa8-96efb86e52eb
from contextlib import contextmanager
@contextmanager
def time_block(label):
    global messages
    start = time.perf_counter()
    yield
    end = time.perf_counter()
    # print(f"[{label}] Took: {end - start:.4f} sec")
    messages += f'$$--fn_placeOrderLoop::time_block::[{label}] Took: {end - start:.4f} sec\n'

# 3.) PLACE ORDER LOOP==========================================================
# this is the only fn that receives messages, so the ones that send them 
# shouldn't print them
    

def fn_placeOrderLoop(request):
    global messages
    messages += f'$$--fn_placeOrderLoop::====================================================================================\n'
    dict_data = json.loads(request.data.decode())
    # print(f'$$--fn_placeOrderLoop::just in::dict_data::{dict_data}') # debug
    
    try:
        list_toSend = dict_data.get('list_toSend')
        messages += f"$$--fn_placeOrderLoop::dict_data received::{dict_data}\n"
        # messages += f"$$--fn_placeOrderLoop::list_toSend::[{len(list_toSend)}]::{list_toSend}\n"
    except Exception as e:
        messages += f"$$--fn_placeOrderLoop::ERROR, message::::::{e}\n"
        # messages += f"$$--fn_placeOrderLoop::ERROR, type:::::::::{type(e).__name__}\n"
        messages += f"$$--fn_placeOrderLoop::ERRORdict_data received::{dict_data}\n"
        # print(messages)
    print(messages) # just wanna see this right away during debug
    preferedIncoming = dict_data.get('preferedIncoming', False)
    
    dict_acceptingLongsShorts = db.collection('booleans').document('acceptingLongsShorts').get().to_dict()
    accepting_longs            = dict_acceptingLongsShorts.get("acceptingLong"        )
    accepting_shorts           = dict_acceptingLongsShorts.get("acceptingShort"       )
    accepting_preferedOnly     = dict_acceptingLongsShorts.get("acceptingPreferedOnly")
    accepting_subAcct              = dict_acceptingLongsShorts.get("acceptingSubAcct"              )
    accepting_percentOfAccount     = dict_acceptingLongsShorts.get("acceptingPercentOfAccount"     )
    accepting_preferedIncomingPref = dict_acceptingLongsShorts.get("acceptingPercentOfAccount_pref")



    percentOfAccount = accepting_percentOfAccount/100 if not preferedIncoming else accepting_preferedIncomingPref/100
    messages += f"$$--fn_placeOrderLoop::preferedIncoming::{preferedIncoming}::{percentOfAccount}::\n"

    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ PLACE ORDER LOOP $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    for orderDict in list_toSend:
        tv_side       = orderDict["side"]
        processedCoin = orderDict["coin"] # already went through fn_phemexSymbolFromTVsymbol before put in dict
        greenLine     = orderDict['tp'] # this is SL and is used to get TP in fn_getTpFromExecPriceAndGreenLine (high/low*buffer)
        tv_close      = orderDict['close'] # this is just for getting contractQty (no need for exact mark or execPriceRp)
        thisSubAcct   = accepting_subAcct # |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
        symbol_phemex = processedCoin
        # with time_block("fn_markPrice"):
        #     tv_close      = fn_markPrice(symbol_phemex)['markPrice'] # still needed for contractQty
        #region: print debug
        
        messages += f'$$--fn_placeOrderLoop::thisSubAcct:::::::{thisSubAcct}\n'
        # messages += f'$$--fn_placeOrderLoop::coin::::::::::::::{processedCoin}\n'
        # messages += f'$$--fn_placeOrderLoop::side::::::::::::::{tv_side}\n'
        # messages += f'$$--fn_placeOrderLoop::makr::::::::::::::{tv_close}\n'
        # messages += f'$$--fn_placeOrderLoop::percentOfAccount::{percentOfAccount}\n'
        
        #endregion
        # the gates (tv_side will determine if order goes through)======================================================
        #region: not accepting long or not accepting shorts---------------------------------------
        # dict_acceptingLongsShorts = db.collection('booleans').document('acceptingLongsShorts').get().to_dict()
        # accepting_longs        = dict_acceptingLongsShorts.get("acceptingLong"        )
        # accepting_shorts       = dict_acceptingLongsShorts.get("acceptingShort"       )
        # accepting_preferedOnly = dict_acceptingLongsShorts.get("acceptingPreferedOnly")
        
        if accepting_preferedOnly and preferedIncoming:
            accepting_longs  == True
            accepting_shorts == True
        else:
            if not accepting_longs and tv_side == 'long':
                tv_side = 'no_longs_today'
            elif not accepting_shorts and tv_side == 'short':
                tv_side = 'no_shorts_today '
        # messages += f'$$--fn_placeOrderLoop::preferedIncoming::::::::{preferedIncoming}\n'
        # messages += f'$$--fn_placeOrderLoop::accepting_preferedOnly::{accepting_preferedOnly}\n'
        # messages += f'$$--fn_placeOrderLoop::accepting_longs:::::::::{accepting_longs}\n'
        # messages += f'$$--fn_placeOrderLoop::accepting_shorts::::::::{accepting_shorts}\n'
        # messages += f'$$--fn_placeOrderLoop::NEW tv_side:::::::::::::{tv_side}\n'
        
        #endregion
        #region: don't open additional position if one already exists----------------------
        # (moot with counterTxt--not if it's not closed by next immediate timeframe)
        ##if tv_side == 'long' or tv_side == 'short':
        ##    b_positionAlreadyOpen = fn_positionAlreadyOpen(symbol_phemex, thisSubAcct) 
        ##    if b_positionAlreadyOpen: 
        ##        tv_side = 'positionAlreadyOpen'
        ##   messages += f'b_positionAlreadyOpen:::{b_positionAlreadyOpen}\n'
        ##   messages += f'tv_side:::::::::::::::::{tv_side}\n')

        #endregion
        # can't open order without enough funds (and amount sent in order)------------------
        if tv_side == 'long' or tv_side == 'short': # int_amountContracts
            int_amountContracts = fn_contractQty(symbol_phemex, tv_close, percentOfAccount, thisSubAcct)
            if int_amountContracts <= 0: # off switch
                tv_side = 'amountContracts <= 0'
            messages += f'$$--fn_placeOrderLoop::int_amountContracts::{int_amountContracts}\n'
        
        # only if we're going through with the order do we you get/set the following-------
        if tv_side == 'long' or tv_side == 'short':
            #region: old tp/sl
            # remember that the tp/sl are reversded because of how highest v1 was set up-->fuck that,
            # let just do it right https://shorturl.at/bcTi1
            # priceSell_sl = tv_close * 1.0200 # $1.020	2.00%	sell - sl - highest
            # priceBuy_tp  = tv_close * 1.0060 # $1.006	0.60%	buy  - tp - high
            # priceSell_tp = tv_close * 0.9940 # $0.994 -0.60%	sell - tp - low
            # priceBuy_sl  = tv_close * 0.9800 # $0.980 -2.00%	buy  - sl - lowest

            priceSell_sl = greenLine
            priceBuy_tp  = None
            priceSell_tp = None
            priceBuy_sl  = greenLine

            # messages += f'$$--fn_placeOrderLoop::priceSell_tp::{priceSell_tp}\n'
            # messages += f'$$--fn_placeOrderLoop::priceSell_sl::{priceSell_sl}\n'
            # messages += f'$$--fn_placeOrderLoop::priceBuy_tp:::{priceBuy_tp }\n'
            # messages += f'$$--fn_placeOrderLoop::priceBuy_sl:::{priceBuy_sl }\n'
            
            #endregion
            #region: exchange, 1.) hedge, 2.) lev 
            exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

            # 1.) oneway/hedged-------------------------------------------------------------
            this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
            # messages += f'$$--fn_placeOrderLoop::this_setPositionModeResponse::{this_setPositionModeResponse}\n'

            # 2.) leverage (cross and max leverage)-----------------------------------------
            # params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2 # for oneway
            params = {'hedged': True}
            setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
            # messages += f'$$--fn_placeOrderLoop::fn_maxLeverage::{setThisLev}\n'
            this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
            messages += f'$$--fn_placeOrderLoop::this_setLeverageResponse::{this_setLeverageResponse}\n'
            print(messages)
            #endregion
        
        def fn_getTpFromExecPriceAndGreenLine(orderID_createResponse, symbol_phemex, dateStartEpoch, greenLine):
            global messages
            execPriceRp = None

            params_fetchedClosedOrders = {
                'symbol'   : symbol_phemex, 
                'currency' : 'USDT', 
                'ordStatus': '7', #1 New(5), PartiallyFilled(6), Untriggered(1), Filled(7), Canceled(8) 
                'ordType'  : '1', #3 Market(1),Limit(2),Stop(3),StopLimit(4),MarketIfTouched(5),LimitIfT...
                'start'    : dateStartEpoch, # 'end': fn_epochIso('2025-04-23 16:43:00'), 
                'offset'   : 0, 
                'limit'    : '200', # change this
                'withCount': 'true'}
            # messages += f'$$--fn_placeOrderLoop::fn_getTpFromExecPriceAndGreenLine::{params_fetchedClosedOrders}\n'

            # https://chatgpt.com/g/g-cKXjWStaE-python/c/68326898-b268-8002-8043-4e3f386ccf40
            for attempt in range(10):  # Try up to 3 times (0, 1, 2)
                json_orderHistory = exchange.fetchClosedOrders(params=params_fetchedClosedOrders)
                for order in json_orderHistory:
                    orderID_closedOrder = order['info'].get('orderId')
                    if orderID_closedOrder == orderID_createResponse:
                        execPriceRp = order['info'].get("execPriceRp")
                        if execPriceRp is not None: # (found it, stop looking (even though this list is small or just one))
                            break  # Found value
                if execPriceRp is not None:
                    # print(f"Attempt {attempt + 1} success::{execPriceRp}")
                    messages += f'$$--fn_placeOrderLoop::fn_getTpFromExecPriceAndGreenLine::Attempt {attempt + 1} success::{execPriceRp}\n'
                    print(messages)
                    break  # Exit retry loop if value was found
                # print(f"Attempt {attempt + 1} failed: execPriceRp is None. Retrying in 2 sec...")
                messages += f'$$--fn_placeOrderLoop::fn_getTpFromExecPriceAndGreenLine::Attempt {attempt + 1} failed: execPriceRp is None. Retrying in 2 sec...\n'
                # messages += f'$$--fn_placeOrderLoop::fn_getTpFromExecPriceAndGreenLine::Attempt {attempt + 1} failed: params::{params_fetchedClosedOrders}\n'
                print(messages)
                time.sleep(2)  # Wait before next attempt

            execPrice = Decimal(execPriceRp)
            # https://docs.google.com/spreadsheets/d/1kJYDStarV1Ws4WUNjlKyw5ByWZA-mN5PLoYhpDdfDSI/edit?pli=1&gid=1847605743#gid=1847605743
            # =e + ( (e-sl) * r)  # entry, sl, rr (0.60_) # tpFromExec sheet
            sl = Decimal(greenLine)
            rr = Decimal('0.60')
            tp = execPrice + ( (execPrice-sl) * rr)
            # print(f'execPrice::{execPrice}, sl::{sl}, tp::{tp}')
            messages += f'$$--fn_placeOrderLoop::fn_getTpFromExecPriceAndGreenLine::execPrice::{execPrice}, sl::{sl}, tp::{tp}\n'
            # after math, convert back to float
            return float(tp)
        # ==============================================================================================================
        # 3.) the long================================entry long==============================================long entry
        # ==============================================================================================================
        if tv_side == 'long':
            type   = "Market"
            side   =  "Buy"
            amount = int_amountContracts
            price  = None
            params = {
                'posSide': 'Long',
                'stopLoss': {'triggerPrice': priceBuy_sl}
                # ,'clOrdID': 'Le ' + signalID # long entry
            }
            b_entrySuccessful = False
            try:
                with time_block("createOrder_long"):
                    thisBuyResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                # messages += f'\nlong_response::{thisBuyResponse}\n'
                ordStatus  = thisBuyResponse['info']['ordStatus']
                orderType  = thisBuyResponse['info']['orderType']
                side       = thisBuyResponse['info']['side']
                orderQtyRq = thisBuyResponse['info']['orderQtyRq']
                stopLossRp = thisBuyResponse['info']['stopLossRp']
                # use fetchMyTrades for execPriceRp-->no, closedOrders
                # messages += f'$$--fn_placeOrderLoop::long_ordStatus:::{ordStatus }\n'
                messages += f'$$--fn_placeOrderLoop::long_entry_orderType:::{orderType }\n'
                # messages += f'$$--fn_placeOrderLoop::long_side::::::::{side      }\n'
                # messages += f'$$--fn_placeOrderLoop::long_orderQtyRq::{orderQtyRq}\n'
                # messages += f'$$--fn_placeOrderLoop::long_stopLossRp::{stopLossRp}\n'
                if ordStatus != 'Suspended':
                    b_entrySuccessful = True
                    # this is was you need from resonse get the tp.....................................................|
                    orderID        = thisBuyResponse['info']['orderID']
                    dateStartEpoch = thisBuyResponse['info']['transactTimeNs'][:13]
                    # messages += f'$$--fn_placeOrderLoop::orderID:::::::::{orderID}\n'
                    # messages += f'$$--fn_placeOrderLoop::dateStartEpoch::{dateStartEpoch}\n'
                    with time_block("fn_getTpFromExecPriceAndGreenLine_long"):
                        tp = fn_getTpFromExecPriceAndGreenLine(orderID, symbol_phemex, dateStartEpoch, greenLine)
                    # messages += f'$$--fn_placeOrderLoop::tp::::::::::::::{tp}\n'
                    priceBuy_tp = tp
                    priceBuy_sl = greenLine # passed in from alertReceived/receiveTriggered                    
            except Exception as e:
                thisErrorMessage_longCreate = str(e)
                messages += f'$$--fn_placeOrderLoop::long_create_ERROR_quit::{thisErrorMessage_longCreate}\n'
                # print(messages)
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
                    with time_block("long_limit"):
                        thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                    # messages += f'$$s long_tp_response::{thisOrderResponse}\n'
                    orderType  = thisOrderResponse['info']['orderType']
                    side       = thisOrderResponse['info']['side']
                    orderQtyRq = thisOrderResponse['info']['orderQtyRq']
                    priceRp    = thisOrderResponse['info']['priceRp']
                    messages += f'$$--fn_placeOrderLoop::long_tp_orderType:::{orderType}\n'
                    # messages += f'$$--fn_placeOrderLoop::long_tp_side::::::::{side}\n'
                    # messages += f'$$--fn_placeOrderLoop::long_tp_orderQtyRq::{orderQtyRq}\n'
                    # messages += f'$$--fn_placeOrderLoop::long_tp_priceRp:::::{priceRp}\n'
                except Exception as e:
                    thisErrorMessage_longTp = str(e)
                    messages += f'$$--fn_placeOrderLoop::long_tp_ERROR::{thisErrorMessage_longTp}\n'
                    # print(messages)
        # ==============================================================================================================
        # 4.) the short==============================entry short=============================================short entry
        # ==============================================================================================================
        elif tv_side == 'short':
            type   = "Market"
            side   =  "Sell"
            amount = int_amountContracts
            price  = None
            params = {
                'posSide': 'Short',
                'stopLoss': {'triggerPrice': priceSell_sl}
                # ,'clOrdID': 'Se ' + signalID # short entry
            }
            b_entrySuccessful = False
            try:
                with time_block("createOrder_short"):
                    thisSellResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                # messages += f'\nshort_response::{thisSellResponse}\n'
                ordStatus  = thisSellResponse['info']['ordStatus']
                orderType  = thisSellResponse['info']['orderType']
                side       = thisSellResponse['info']['side']
                orderQtyRq = thisSellResponse['info']['orderQtyRq']
                stopLossRp = thisSellResponse['info']['stopLossRp']
                # messages += f'$$--fn_placeOrderLoop::short_ordStatus:::{ordStatus }\n'
                messages += f'$$--fn_placeOrderLoop::short_entry_orderType:::{orderType }\n'
                # messages += f'$$--fn_placeOrderLoop::short_side::::::::{side      }\n'
                # messages += f'$$--fn_placeOrderLoop::short_orderQtyRq::{orderQtyRq}\n'
                # messages += f'$$--fn_placeOrderLoop::short_stopLossRp::{stopLossRp}\n'
                if ordStatus != 'Suspended':
                    b_entrySuccessful = True
                    # this is was you need from resonse get the tp.....................................................|
                    orderID        = thisSellResponse['info']['orderID']
                    dateStartEpoch = thisSellResponse['info']['transactTimeNs'][:13]
                    # messages += f'$$--fn_placeOrderLoop::orderID:::::::::{orderID}\n'
                    # messages += f'$$--fn_placeOrderLoop::dateStartEpoch::{dateStartEpoch}\n'
                    with time_block("fn_getTpFromExecPriceAndGreenLine_short"):
                        tp = fn_getTpFromExecPriceAndGreenLine(orderID, symbol_phemex, dateStartEpoch, greenLine)
                    # messages += f'$$--fn_placeOrderLoop::tp::::::::::::::{tp}\n'
                    priceSell_tp = tp
                    priceSell_sl = greenLine # passed in from alertReceived/receiveTriggered 
            except Exception as e:
                thisErrorMessage_shortCreate = str(e)
                messages += f'$$--fn_placeOrderLoop::short_create_ERROR_quit::{thisErrorMessage_shortCreate}\n'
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
                    # messages += f'short_tp_response::{thisOrderResponse}\n'
                    orderType  = thisOrderResponse['info']['orderType']
                    side       = thisOrderResponse['info']['side']
                    orderQtyRq = thisOrderResponse['info']['orderQtyRq']
                    priceRp    = thisOrderResponse['info']['priceRp']
                    messages += f'$$--fn_placeOrderLoop::short_tp_orderType:::{orderType}\n'
                    # messages += f'$$--fn_placeOrderLoop::short_tp_side::::::::{side}\n'
                    # messages += f'$$--fn_placeOrderLoop::short_tp_orderQtyRq::{orderQtyRq}\n'
                    # messages += f'$$--fn_placeOrderLoop::short_tp_priceRp:::::{priceRp}\n'
                except Exception as e:
                    thisErrorMessage_shortTp = str(e)
                    messages += f'$$--fn_placeOrderLoop::short_tp_ERROR::{thisErrorMessage_shortTp}\n'
                    # print(messages)
        # no order creation-------------------------------------------------------------
        else:
            # messages += f'$$--fn_placeOrderLoop::no order creation^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n'
            pass
    messages += '$$--fn_placeOrderLoop::end of the line--^^^^after the order loop^^^^^^^^^^^^^^^^^^^^^^^^^^\n\n'

    print(messages)
    return 'fn_placeOrderLoop returned' 