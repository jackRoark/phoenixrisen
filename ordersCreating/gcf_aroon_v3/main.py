# now this is main.py from ordersCreating\manual\buyStop_6vars.py
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import datetime
from datetime import timezone

def fn_orderCreate_response(request):
    messages = '<style> body { background-color: #12110e; color:#6b520d; font-family:"Consolas"} </style>messages_none yet<BR>\n'
    # tradingview vars `````````````````````````````````````````````````````````````````````````````````````````````````
    jsonFromTV = request.get_json()   
    tv_ticker       =       jsonFromTV.get("ticker")  
    tv_timeBarClose =       jsonFromTV.get("thisTimeBarClose")  
    tv_side         =       jsonFromTV.get("side")  
    tv_close        = round(float(jsonFromTV.get("close")), 6) 
    tv_exit         = round(float(jsonFromTV.get("exit")), 6)
    tv_tp           = round(float(jsonFromTV.get("tp")), 6)
    tv_sl           = round(float(jsonFromTV.get("sl")), 6)

    coin = tv_ticker.replace("USDT.P", "").replace("PHEMEX:", "") #why do you need this if fn_phemexSymbolFromTVsymbol does it
    # symbol_phemex = fn_phemexSymbolFromTVsymbol(coin) moved into loop

    tuples_tpSlSubaccts = [
        # (1  , 1, 'zwei'),
        # (0.8, 1, 'drei'),
        # ('gift', 'short', 'near'),
        # ('gift', 'short', 'SUI'),
('acht', 'short', contract, 'LINKUSDT'),
('acht', 'short', contract, 'FTMUSDT'),
('acht', 'short', contract, 'NFPUSDT'),
('acht', 'short', contract, 'MINAUSDT'),
('acht', 'short', contract, 'SUSHIUSDT'),
('acht', 'short', contract, 'GLMUSDT'),
('acht', 'short', contract, 'ONEUSDT'),
('acht', 'short', contract, 'TRUUSDT'),
('acht', 'short', contract, 'ORBSUSDT'),
('neun', 'short', contract, 'hippo'),
('neun', 'short', contract, 'act'),
('neun', 'short', contract, 'swell')
        ]
    
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ PLACE ORDER LOOP $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    for tup in tuples_tpSlSubaccts:
        # print(f'tp::{tup[0]} sl::{tup[1]} sub-acct::{tup[2]}')
        thisTP      = tup[0] # used only for signalID now
        thisSL      = tup[1] # used only for signalID now
        # thisSubAcct = tup[2]
        thisSubAcct = tup[0] 
        tv_side     = tup[1] 
        coin        = tup[2]
        symbol_phemex = fn_phemexSymbolFromTVsymbol(coin) # moved into this loop-->why?-->so you can pass whatever in the tuple
        tv_close      = fn_markPrice(symbol_phemex)['markPrice']

        # bandUpper = fn_bandUpperLower('upper', tv_side, tv_close, tv_high, tv_low, tv_atr3, thisTP, thisSL)
        # bandLower = fn_bandUpperLower('lower', tv_side, tv_close, tv_high, tv_low, tv_atr3, thisTP, thisSL)
        
        tv_strat = 'highest2'
        signalID = coin + "_" + tv_timeBarClose.replace(".", "").replace(" ", "-").replace(":", "")[2:-2] + "_" + \
                    thisSubAcct + "_" + tv_strat + "_" + str(thisTP) + "_" + str(thisSL).replace(".", "") + "_" + \
                    str(datetime.datetime.now(timezone.utc).timestamp())
        messages = (messages + f'signalID::::{signalID}<BR>\n'
                                f'tv_side::::{tv_side }<BR>\n'
                                f'tv_close:::{tv_close}<BR>\n'
                                f'tv_exit::::{tv_exit }<BR>\n'
                                f'tv_tp  ::::{tv_tp   }<BR>\n'
                                f'tv_sl  ::::{tv_sl   }<BR>\n'
        )

        # the gates (tv_side will determine if order goes through)======================================================

        # not acception long or not acception shorts---------------------------------------
        accepting_longs  = True
        accepting_shorts = True
        if not accepting_longs and tv_side == 'long':
            tv_side = 'no_longs_today'
        elif not accepting_shorts and tv_side == 'short':
            tv_side = 'no_shorts_today '
        messages = (messages + f'accepting_longs::::{accepting_longs}<BR>\n'
                                f'accepting_shorts:::::{accepting_shorts}<BR>\n'
                                f'tv_side::::{tv_side}<BR>\n')

        # don't open additional position if one already exists-------------------------------
        ### if tv_side == 'long' or tv_side == 'short':
        ###     b_positionAlreadyOpen = fn_positionAlreadyOpen(symbol_phemex, thisSubAcct) 
        ###     if b_positionAlreadyOpen: 
        ###         tv_side = 'positionAlreadyOpen'
        ###     messages = (messages + f'b_positionAlreadyOpen:::{b_positionAlreadyOpen}<BR>\n'
        ###                            f'tv_side:::::::::::::::::{tv_side}<BR>\n')

        # can't open order without enough funds--------------------------------------------
        if tv_side == 'long' or tv_side == 'short':
            int_amountContracts = fn_contractQty(symbol_phemex, tv_close, 0.03, thisSubAcct)
            if int_amountContracts <= 0:
                tv_side = 'amountContracts <= 0'
            messages = (messages + f'int_amountContracts::{int_amountContracts}<BR>\n'
                                    f'tv_side::::::::::::::{tv_side}<BR>\n')

        # only if we're going through with the order do we you get/set the following--------
        if tv_side == 'long' or tv_side == 'short':
            #region: tp,sl
            # remember that the tp/sl are reversded because of how highest v1 was set up
            # priceSell_tp = tv_close - (tv_exit - tv_sl)
            priceSell_tp = tv_close * 0.9500 
            # priceSell_sl = tv_exit
            priceSell_sl = tv_close * 1.0126
            # priceBuy_tp  = tv_close + tv_sl - tv_exit
            priceBuy_tp  = tv_close * 1.0500
            # priceBuy_sl  = tv_exit
            priceBuy_sl  = tv_close * 0.9874 
            messages = (messages + f' priceSell_tp::{priceSell_tp}<BR>\n'
                                f' priceSell_sl::{priceSell_sl}<BR>\n'
                                f' priceBuy_tp:::{priceBuy_tp }<BR>\n'
                                f' priceBuy_sl:::{priceBuy_sl }<BR>\n'
            )
            #endregion
            #region: exchange, hedge & lev 
            exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

            # 1.) oneway/hedged-------------------------------------------------------------
            this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
            messages = messages + f'this_setPositionModeResponse::{this_setPositionModeResponse}<BR>\n'
            # print(messages)

            # 2.) leverage (cross and max leverage)-----------------------------------------
            # params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2 # for oneway
            params = {'hedged': True}
            setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
            messages = messages + f'fn_maxLeverage::{setThisLev}<BR>\n'
            this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
            messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
            # print(messages)
            #endregion

        # 3.) the long================================entry long==============================================long entry
        if tv_side == 'long':
            type   = "Market"
            side   =  "Buy"
            amount = int_amountContracts
            price  = None
            params = {
                'posSide': 'Long',
                # 'stopLoss': {'triggerPrice': priceBuy_sl},
                'clOrdID': 'Le ' + signalID # long entry
            }
            b_entrySuccessful = False
            try:
                thisBuyResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                messages = messages + f'\nlong_response::{thisBuyResponse}<BR><BR>\n'            
                execStatus = thisBuyResponse['info']['execStatus']
                ordStatus  = thisBuyResponse['info']['ordStatus']
                messages = messages + f'execStatus::{execStatus}<BR><BR>\n'
                messages = messages + f'ordStatus:::{ordStatus}<BR><BR>\n'
                if ordStatus != 'Suspended':
                    b_entrySuccessful = True
            except Exception as e:
                thisErrorMessage = str(e)
                messages = messages + f'long_ERROR_quit::{thisErrorMessage}<BR><BR>\n'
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
                    messages = messages + f'long_tp_response::{thisOrderResponse}<BR><BR>\n'
                except Exception as e:
                    thisErrorMessage = str(e)
                    messages = messages + f'long_tp_ERROR::{thisErrorMessage}<BR><BR>\n'
        # 4.) the short==============================entry short=============================================short entry
        elif tv_side == 'short':
            type   = "Market"
            side   =  "Sell"
            amount = int_amountContracts
            price  = None
            params = {
                'posSide': 'Short',
                # 'stopLoss': {'triggerPrice': priceSell_sl},
                'clOrdID': 'Se ' + signalID # short entry
            }
            b_entrySuccessful = False
            try:
                thisSellResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                messages = messages + f'\nshort_response::{thisSellResponse}<BR><BR>\n'
                execStatus = thisSellResponse['info']['execStatus']
                ordStatus  = thisSellResponse['info']['ordStatus']
                messages = messages + f'execStatus::{execStatus}<BR><BR>\n'
                messages = messages + f'ordStatus:::{ordStatus}<BR><BR>\n'
                if ordStatus != 'Suspended':
                    b_entrySuccessful = True
            except Exception as e:
                thisErrorMessage = str(e)
                messages = messages + f'short_ERROR::{thisErrorMessage}<BR><BR>\n'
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
                    messages = messages + f'short_tp_response::{thisOrderResponse}<BR><BR>\n'
                except Exception as e:
                    thisErrorMessage = str(e)
                    messages = messages + f'short_tp_ERROR::{thisErrorMessage}<BR><BR>\n'
        # no order creation-------------------------------------------------------------
        else:
            messages = messages + f'::no order creation::<BR><BR>\n'
    
    # after tuple loop, end fn
    return messages
