# ~~~~ccxt~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import ccxt
import config
import datetime
exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})
#endregion
def fn_orderCreate_response(request):

    #region: signal receive from tv~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    jsonFromTV = request.get_json()

    tv_ticker    = jsonFromTV.get("ticker")  
    coin         = jsonFromTV.get("ticker").replace("USDPERP", "")
    tv_side      = jsonFromTV.get("side")
    tv_bandUpper = jsonFromTV.get("bandUpper")
    tv_bandLower = jsonFromTV.get("bandLower") 
    #endregion  
    # order create~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    #region: vars

    # ~~~~set risk
    # ~~~~set leverage
    # ~~~~create order
    symbol = coin + "/USD:USD"
    spacetime = datetime.datetime.now().strftime('%y%m%d_%H%M') # for client order id
    amountContracts = 1        # number of contracts calculated for 3% of account
    lastOrMark = "ByLastPrice" #  ByLastPrice/ByMarkPrice

    price_tp_L = tv_bandUpper
    price_sl_L = tv_bandLower
    lig_L      = 0.7967 #jsut for reference

    lig_S      = 1.5912 #jsut for reference
    price_sl_S = tv_bandUpper
    price_tp_S = tv_bandLower

    long_EntrySLm_TPl  = True if "passedLong"  in jsonFromTV.get("m_sr") else False
    short_EntrySLm_TPl = True if "passedShort" in jsonFromTV.get("m_sr") else False
    #endregion
 
    if long_EntrySLm_TPl:
        type   = "Market"
        side   =  "Buy"
        amount = amountContracts
        price  = None # None if market, else price_entry
        params = {
            'stopLossPrice': price_sl_L,
            'clOrdID': "long_EntrySLm" + "__" + spacetime,
            "triggerType": lastOrMark
        }
        # thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
        try:
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)

            # print(thisOrderResponse)
        # except ccxt.base.errors as e:
        #     print(exchange.id, 'network error:', str(e))
        #     # retry or whatever
        # except ccxt.NetworkError as e:
        #     print(exchange.id, 'network error:', str(e))
        #     # retry or whatever
        #     # ...
        # except ccxt.ExchangeError as e:
        #     print(exchange.id, 'exchange error:', str(e))
        #     # retry or whatever
        #     # ...
        except Exception as e:
            # print('failed with:', str(e))
            thisOrderResponse = str(e)
            # retry or whatever
            # ...
        # quit()





    else:
        thisOrderResponse = "no long nor short signal from tv"


    return thisOrderResponse

    
    errorMixed1 = "phemex does not have market symbol WAV3ES/USD:USD"
    errorMixed2 = "invalid literal for int() with base 10: '1wwwwwwww20'"
    errorMixed2 = 'phemex {"code":39999,"msg":"Error in place order","data":null}'