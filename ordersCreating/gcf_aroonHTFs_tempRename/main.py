# from main_original.py formerly main.py
# now it's being used for deta:
from fn_firestoreInsert import *
    # firebase_admin #now it's being used for deta
        # fns_misc
# import ccxt
# import config
# import datetime
from time import sleep
# from fns_misc import * already called inside of fn_firestoreInsert above
# exchange = ccxt.phemex({
#     'apiKey': config.API_KEY__PHEMEX,
#     'secret': config.SECRET_KEY__PHEMEX,
#     'options': {
#         'defaultType': 'swap'
#     }
# })
# exchange.load_markets()
from fns_ccxt import *

def fn_orderCreate_response(request):
    debug_thisMarketID_for_scnd_orderDetails_e = "debug_thisMarketID_none yet"
    messages = '<style> body { background-color: #12110e; color:#6b520d; font-family:"Consolas"} </style>messages_none yet<BR>\n'

    # tradingview vars `````````````````````````````````````````````````````````````````````````````````````````````````
    jsonFromTV = request.get_json()   
    tv_ticker           =       jsonFromTV.get("ticker")  
    # tv_side             =       jsonFromTV.get("side")  
    tv_timeBarClose     =       jsonFromTV.get("thisTimeBarClose")
    # tv_bandUpper      =       jsonFromTV.get("bandUpper")
    # tv_bandLower      =       jsonFromTV.get("bandLower") 
    tv_close            = float(jsonFromTV.get("close"))      
    tv_strat            =       jsonFromTV.get("stratName")
    tv_atr14            = float(jsonFromTV.get("atr")) 

    coin = tv_ticker.replace("USDT.P", "")
    symbol = fn_phemexSymbolFromTVsymbol(tv_ticker)
    tv_side  = 'long' if 'long' in tv_strat else 'short' # just keeping the old variable name

    # proceed only if incoming side matches desired side````````````````````````````````````````````````````````````````
    coinSides = {
'1INCH':'long',
'ARKM':'long',
'CELO':'long',
'CELR':'long',
'DENT':'long',
'GALA':'long',
'GAL':'long',
'GMX':'long',
'HOT':'long',
'ICX':'long',
'MASK':'long',
'MINA':'long',
'MTL':'long',
'ORDI':'long',
'RAD':'long',
'SAND':'long',
'STG':'long',
'SXP':'long',
'THETA':'long',
'VET':'long',
'YFI':'long',

'APT':'short',
'ARPA':'short',
'FIL':'short',
'FTM':'short',
'GRT':'short',
'HIGH':'short',
'ICX':'short',
'MANA':'short',
'MAV':'short',
'YFI':'short',
'ZEC':'short'
}
    if tv_side != coinSides.get(coin):
        messages = messages + f'tv_side != coinSides<BR>\n'
        return messages
    # else:
    #     messages = messages + f'it went through<BR>\n'
    #     return messages

    tuples_tpSlSubaccts =[
        (10, 1.5, 'eins' ),
        (10, 2  , 'zwei' ),
        (10, 3  , 'drei' ),
        (5 , 1.5, 'fier' ),
        (5 , 2  , 'five' ),
        (5 , 3  , 'sechs')
        ]
    
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ PLACE ORDER LOOP $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    for tup in tuples_tpSlSubaccts:
        print(f'tp::{tup[0]} sl::{tup[1]} sub-acct::{tup[2]}')
        thisTP      = tup[0]
        thisSL      = tup[1]
        thisSubAcct = tup[2]

        # thisTP and thisTP are actually atr multipliers, so the bandUpper/Lower have to be calculated here now. before they were 
        # calculated in ma-220-309pine and sent here. now we just need the atr sent here, and the close.
        tv_bandUpper = fn_bandUpperLower('upper', tv_side, tv_close, tv_atr14, thisTP, thisSL)
        tv_bandLower = fn_bandUpperLower('lower', tv_side, tv_close, tv_atr14, thisTP, thisSL)
        subAcct      = thisSubAcct

        # subAcctName = config.SUB_ACCOUNT #get above
        signalID = coin + "_" + tv_timeBarClose.replace(".", "").replace(" ", "-").replace(":", "")[2:-2] + "_" + \
                subAcct + "_" + tv_strat + "_" + str(thisTP) + "_" + str(thisSL).replace(".", "")

        # firestore insert signal ``````````````````````````````````````````````````````````````````````````````````````````
        fn_firestoreInsert_tv(signalID, jsonFromTV) 

        messages = (messages + f'signalID::::::{signalID}<BR>\n'
                               f'thisStrat:::::{tv_strat}<BR>\n'
                               f'tv_bandUpper::{tv_bandUpper}<BR>\n'
                               f'tv_close::::::{tv_close}<BR>\n'
                               f'tv_bandLower::{tv_bandLower}<BR>\n'
        )
        
        # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
        #region: start "if not fn_positionAlreadyOpen(symbol):" vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
        b_positionAlreadyOpen = fn_positionAlreadyOpen(symbol, subAcct) 
        if b_positionAlreadyOpen: 
            messages = messages + f'b_positionAlreadyOpen:::{b_positionAlreadyOpen}<BR>\n'
            return messages
        
        int_amountContracts = fn_contractQty(symbol, tv_close, 0.03, subAcct)
        if int_amountContracts <= 0:
            messages = messages + f'int_amountContracts::{int_amountContracts}<BR>\n'
            return messages
            
        messages = (messages + f'fn_positionAlreadyOpen_b:::{b_positionAlreadyOpen}<BR>\n' +
                                f'int_amountContracts_b::{int_amountContracts}<BR>\n'
        )

        # orderCreate *condition*```````````````````````````````````````````````````````````````````````````````````````
        long_EntrySLm_TPl  = (True if tv_side == 'long'
                                    # and not b_positionAlreadyOpen #why's this here again?--> now it IS needed
                                    # and amountContracts > 0
                                    else False)
        short_EntrySLm_TPl = (True if tv_side == 'short'
                                    # and not b_positionAlreadyOpen
                                    # and amountContracts > 0
                                    else False)            
        messages = messages + f'long_EntrySLm_TPl::{long_EntrySLm_TPl}<BR>\n'
        messages = messages + f'short_EntrySLm_TPl::{short_EntrySLm_TPl}<BR>\n'

        lastOrMark = "ByLastPrice"
        price_tp_L = tv_bandUpper
        price_sl_L = tv_bandLower
        price_sl_S = tv_bandUpper
        price_tp_S = tv_bandLower

        # for set_position_mode, set_leverage, createOrder below````````````````````````````````````````````````````````
        exchange = fn_getExchangeForThisSubAcct(subAcct)

        # leverage (see ordersCreating\positionMode.py) ````````````````````````````````````````````````````````````````
        setThisLev = 100 # whatever--it isn't needed but required in set_leverage()--see 'set_leverage(...)' in:
        #region: lev/mode notes
        # C:\Users\newye\AppData\Local\Programs\Python\Python39\Lib\site-packages\ccxt\phemex.py
        # you will also see above that if the 'settle' for this symbol is 'USDT', 'leverageRr' is set to 0, which as you may
        # recall, is what switches the leverage to cross from isolated. See docs for the old USD: 
        # https://github.com/phemex/phemex-api-docs/blob/master/Public-Contract-API-en.md#marginModeAndLeverage See also:
        # https://github.com/phemex/phemex-api-docs/blob/master/Public-Hedged-Perpetual-API.md#set-leverage for the new 
        # way for leverage. However, *** FIRST ***, you must make sure the new "Position Mode" is set to 'OneWay' and not
        # 'Hedged' See set_position_mode(...) at phemex.py as well and also: 
        # https://github.com/phemex/phemex-api-docs/blob/master/Public-Hedged-Perpetual-API.md#switch-position-mode-synchronously
        # 4/10/23 1:11P Monday another change. now I have to use params
        # position mode.........................................................
        this_setPositionModeResponse = exchange.set_position_mode(hedged=False, symbol=symbol)
        messages = messages + f'this_setPositionModeResponse::{this_setPositionModeResponse}<BR>\n'
        # leverage..............................................................
        params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2
        this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol, params=params)
        messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
        #endregion

        # 1st insert (from order response)==============================================================================
        if long_EntrySLm_TPl:#||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG|||
            
            # ``````````````````````````````````````````````sl``````````````long
            type   = "Market"
            side   =  "Buy"
            amount = int_amountContracts
            price  = None # None if market, else price_entry
            params = {
                'stopLossPrice': price_sl_L,
                'clOrdID': "an entry and an sl - long", 
                "triggerType": lastOrMark
            }
            try:
                thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
                debug_thisMarketID_for_scnd_orderDetails_e = thisOrderResponse.get("id")
                print("debug_thisMarketID_for_scnd_orderDetails_e: ", debug_thisMarketID_for_scnd_orderDetails_e)
                fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_EntrySLm_long")
                messages = messages + f'first_oc_EntrySLm_long::{thisOrderResponse}<BR><BR>\n'
            except Exception as e:
                thisErrorMessage = str(e)
                fn_firestoreInsert_error("first_oc_EntrySLm_long_ERROR", signalID, thisErrorMessage)
                messages = messages + f'first_oc_EntrySLm_long_ERROR::{thisErrorMessage}<BR><BR>\n'
        
            # ``````````````````````````````````````````````tp``````````````long
            type   = "Limit"
            side   =  "Sell"
            amount = int_amountContracts
            price  = price_tp_L
            params = {
                'clOrdID': "a tp long",
                "triggerType": lastOrMark, 
                'closeOnTrigger': True
            }
            try:
                thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
                fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_TPl_long")
                messages = messages + f'first_oc_TPl_long::{thisOrderResponse}<BR><BR>\n'
            except Exception as e:
                thisErrorMessage = str(e)
                fn_firestoreInsert_error("first_oc_TPl_long_ERROR", signalID, thisErrorMessage)
                messages = messages + f'first_oc_TPl_long_ERROR::{thisErrorMessage}<BR><BR>\n'

        elif short_EntrySLm_TPl:#||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||
            
            # ``````````````````````````````````````````````sl`````````````short
            type   = "Market"
            side   =  "Sell"
            amount = int_amountContracts
            price  = None # None if market, else price_entry
            params = {
                'stopLossPrice': price_sl_S,
                'clOrdID': "an entry and a sl - short",
                "triggerType": lastOrMark
            }
            try:
                thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
                debug_thisMarketID_for_scnd_orderDetails_e = thisOrderResponse.get("id")
                fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_EntrySLm_short")
                messages = messages + f'first_oc_EntrySLm_short::{thisOrderResponse}<BR><BR>\n'
            except Exception as e:
                thisErrorMessage = str(e)
                fn_firestoreInsert_error("first_oc_EntrySLm_short_ERROR", signalID, thisErrorMessage)
                messages = messages + f'first_oc_EntrySLm_short_ERROR::{thisErrorMessage}<BR><BR>\n' \
                                        f'price_sl_S::{price_sl_S}<BR>\n'
        
            # ``````````````````````````````````````````````tp`````````````short 
            type   = "Limit"
            side   =  "Buy"
            amount = int_amountContracts
            price  = price_tp_S
            params = {
                'clOrdID': "a tp short",
                "triggerType": lastOrMark, 
                'closeOnTrigger': True
            }
            try:
                thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
                fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_TPl_short")
                messages = messages + f'first_oc_TPl_short::{thisOrderResponse}<BR><BR>\n'
            except Exception as e:
                thisErrorMessage = str(e)
                fn_firestoreInsert_error("first_oc_TPl_short_ERROR", signalID, thisErrorMessage) 
                messages = messages + f'first_oc_TPl_short_ERROR::{thisErrorMessage}<BR>\n' \
                                        f'price_tp_S::{price_tp_S}<BR>\n'

        else:#|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR
                # neither short nor long. wtf? record error
                debug_thisMarketID_for_scnd_orderDetails_e = f'this one was a failed or rather not a passed. check the following:<BR><BR>\n' \
                                                        f'long_EntrySLm_TPl     ::{long_EntrySLm_TPl}<BR><BR>\n' \
                                                        f'short_EntrySLm_TPl    ::{short_EntrySLm_TPl}<BR><BR>\n' \
                                                        f'tv_side               ::{tv_side}<BR><BR>\n' \
                                                        f'fn_positionAlreadyOpen::{str(fn_positionAlreadyOpen(symbol))}<BR><BR>\n' \
                                                        f'int_amountContracts       ::{int_amountContracts}<BR><BR>\n' 
                thisErrorMessage = (f'tneitherShortNorLong_ERROR::: v_side::{tv_side} <BR><BR>\n'
                                    f'fn_positionAlreadyOpen::{str(fn_positionAlreadyOpen(symbol))} <BR><BR>\n'
                                    f'int_amountContracts::{int_amountContracts} <BR><BR>\n'
                                    )
                fn_firestoreInsert_error("neitherShortNorLong_ERROR", signalID, thisErrorMessage) 
                messages = messages + f'neitherShortNorLong::{thisErrorMessage}<BR><BR>\n'

        #endregion end "if not fn_positionAlreadyOpen(symbol):" ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ end PLACE ORDER LOOP $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    # $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    
    # import sys
    # dict_3things = {'PYTHON Version': sys.version, 
    #                 'CCXT Version:': ccxt.__version__, 
    #                 'sys.path': sys.path}
    # print('dict_3things:::', dict_3things)

    return messages