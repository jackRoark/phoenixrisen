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
    tv_close        = float(jsonFromTV.get("close")) 
    tv_exit         = float(jsonFromTV.get("exit"))

    coin = tv_ticker.replace("USDT.P", "").replace("PHEMEX:", "")
    symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)

    tuples_tpSlSubaccts = [
        # (1  , 1, 'zwei'),
        # (0.8, 1, 'drei'),
        (7, 7, 'sechs')
        ]
    
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ PLACE ORDER LOOP $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    for tup in tuples_tpSlSubaccts:
        # print(f'tp::{tup[0]} sl::{tup[1]} sub-acct::{tup[2]}')
        thisTP      = 'noTP' # 1percentLimit
        thisSL      = tv_exit
        thisSubAcct = tup[2]

        # bandUpper = fn_bandUpperLower('upper', tv_side, tv_close, tv_high, tv_low, tv_atr3, thisTP, thisSL)
        # bandLower = fn_bandUpperLower('lower', tv_side, tv_close, tv_high, tv_low, tv_atr3, thisTP, thisSL)
        
        tv_strat = 'highest'
        signalID = coin + "_" + tv_timeBarClose.replace(".", "").replace(" ", "-").replace(":", "")[2:-2] + "_" + \
                    thisSubAcct + "_" + tv_strat + "_" + str(thisTP) + "_" + str(thisSL).replace(".", "") + "_" + \
                    str(datetime.datetime.now(timezone.utc).timestamp())
        messages = (messages + f'signalID::::{signalID}<BR>\n'
                                f'tv_side::::{tv_side}<BR>\n'
                                f'thisTP:::::{thisTP}<BR>\n'
                                f'thisSL:::::{thisSL} not used yet<BR>\n'
                                # f'bandUpper::{bandUpper}<BR>\n'
                                # f'bandLower::{bandLower}<BR>\n'
                                # f'tv_high::::{tv_high }<BR>\n'
                                # f'tv_low:::::{tv_low  }<BR>\n'
                                f'tv_close:::{tv_close}<BR>\n'
        )
        int_amountContracts = fn_contractQty(symbol_phemex, tv_close, 0.03, thisSubAcct)
        if int_amountContracts <= 0:
            messages = messages + f'int_amountContracts::{int_amountContracts}<--L@@K!<BR>\n'
            return messages

#region: tp,sl,not used
        # priceBuy_limTrig    = tv_high
        # priceBuy_tp       = bandUpper 
        # priceBuy_tp       = tv_close * 1.01
        # price_tp_L          = tv_high * 1.01 # original nomenclature
        # price_tp_L_1        = price_tp_L + 1
        # priceBuy_sl       = bandLower 
        
        # priceSell_limTrig   = tv_low
        # priceSell_tp      = bandLower 
        # priceSell_tp      = tv_close * 0.99
        # price_tp_S          = tv_low * 0.99
        # priceSell_sl      = bandUpper 
        # messages = (messages + #f'priceBuy_limTrig:::{priceBuy_limTrig}<BR>\n'
        #                        f'price_tp_L:::::::::{price_tp_L}<BR>\n'
        #                        #f'priceSell_limTrig::{priceSell_limTrig}<BR>\n'
        #                        f'price_tp_S:::::::::{price_tp_S}<BR>\n'
        # )

#endregion
        # the gates---------------------------------------------------------------------
        accepting_longs  = True
        accepting_shorts = True
        if not accepting_longs and tv_side == 'long':
            tv_side = 'no_longs_today'
        elif not accepting_shorts and tv_side == 'short':
            tv_side = 'no_shorts_today '
        messages = (messages + f'accepting_longs::::{accepting_longs}<BR>\n'
                                f'accepting_shorts:::::{accepting_shorts}<BR>\n'
                                f'tv_side::::{tv_side}<BR>\n'
        )
        
        # for set_position_mode, set_leverage, createOrder below````````````````````````
        exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

        #region: hedge & lev
        # 1.) oneway/hedged-------------------------------------------------------------
        this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
        messages = messages + f'this_setPositionModeResponse::{this_setPositionModeResponse}<BR>\n'
        # print(messages)

        # 2.) leverage (cross and max leverage)-----------------------------------------
        # params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2 # for oneway
        params = {'hedged': True}
        setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
        this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
        messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
        # print(messages)
        #endregion

        # first make sure this coin is not already over-extended------------------------
        params_fetchedOpenOrders = {'symbol': symbol_phemex} # symbol has to be first argumanet in function, instead of in params
        list_fetchedOpenOrders = exchange.fetchOpenOrders( symbol=symbol_phemex, params=params_fetchedOpenOrders    ) 
        if len(list_fetchedOpenOrders) >= 3:
            tv_side = 'overExtended'
        messages = messages + f'tv_side_overExtended::{tv_side}<BR>\n'

        # 3.) the long================================entry long==============================================long entry
        if tv_side == 'long':
            type   = "Market"
            side   =  "Buy"
            amount = int_amountContracts
            price  = None
            params = {
                'posSide': 'Long',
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
            ### # `````````````````````````````````````````tp long`````````````````````````````````````````````long tp limit
            ### type   = "Limit"
            ### side   =  "Sell"
            ### amount = int_amountContracts
            ### price  = price_tp_L
            ### params = {
            ###     'posSide': 'Long',
            ###     'clOrdID': "Lt " + signalID, # long tp
            ###     "triggerType": "ByLastPrice", 
            ###     'closeOnTrigger': True
            ### }
            ### if b_entrySuccessful == True:
            ###     try:
            ###         thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
            ###         messages = messages + f'long_tp_response::{thisOrderResponse}<BR><BR>\n'
            ###     except Exception as e:
            ###         thisErrorMessage = str(e)
            ###         messages = messages + f'long_tp_ERROR::{thisErrorMessage}<BR><BR>\n'
        # 4.) the short==============================entry short=============================================short entry
        elif tv_side == 'short':
            type   = "Market"
            side   =  "Sell"
            amount = int_amountContracts
            price  = None
            params = {
                'posSide': 'Short',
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
            ### # ```````````````````````````````````````tp short`````````````````````````````````````````````short tp limit
            ### type   = "Limit"
            ### side   =  "Buy"
            ### amount = int_amountContracts
            ### price  = price_tp_S
            ### params = {
            ###     'posSide': 'Short',
            ###     'clOrdID': "St " + signalID, # short tp
            ###     "triggerType": "ByLastPrice", 
            ###     'closeOnTrigger': True
            ### }
            ### if b_entrySuccessful == True:
            ###     try:
            ###         thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
            ###         messages = messages + f'short_tp_response::{thisOrderResponse}<BR><BR>\n'
            ###     except Exception as e:
            ###         thisErrorMessage = str(e)
            ###         messages = messages + f'short_tp_ERROR::{thisErrorMessage}<BR><BR>\n'
        # no order creation-------------------------------------------------------------
        else:
            messages = messages + f'::no order creation::<BR><BR>\n'
    
    # after tuple loop, end fn
    return messages
