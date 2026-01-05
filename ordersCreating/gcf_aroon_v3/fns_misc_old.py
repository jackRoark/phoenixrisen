# functions used in live~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# primarily phemex

import requests
import math
phemexEndpoint          = "https://api.phemex.com/exchange/public/cfg/v2/products"
phemexEndpointNewer     = "https://api.phemex.com/public/products"
# see git log/previous versions for old notes
def fn_phemexSymbolFromTVsymbol(tvSymbol, andMargins=False):    
    json_phemex = requests.get(phemexEndpoint).json()
    # capitalize "u" to keep it in name
    symbolRoot = tvSymbol.replace(".P", "").replace("u", "").upper().replace('USDT', '').replace('1', '').replace('0', '').replace("PHEMEX:", "")
    foundSymbol = "dunnoYet"

    for product in json_phemex["data"]["products"]:
        symbolPhemex   = product.get("symbol")
        settleCurrency = product.get("settleCurrency")
        # print('settleCurrency', settleCurrency)
        status         = product.get("status")
        if (
            settleCurrency == "USDT"   and
            status         == "Listed" and
            symbolRoot     == symbolPhemex.replace("u", "").upper().replace('USDT', '').replace('1', '').replace('0', '')
            # this_symbolCurrency == settleCurrency
            ):
            foundSymbol = symbolPhemex             
            # once you find it, stop looking, otherwise the var will be over-
            # written-->why? ...fix that? now that there's also USDT?
            break
        else:
            foundSymbol = f"'{symbolRoot} not found!"
    return foundSymbol
print('OLDDDD:::this is fns_misc from gcf_aroon_v3')
#region: tests
# print("('u1000SHIBUSDT'))", fn_phemexSymbolFromTVsymbol('u1000SHIBUSDT'))
# print("('DOGEUSDT.P'))", fn_phemexSymbolFromTVsymbol('DOGEUSDT.P'))
# print("('1000SHIBUSDT'))", fn_phemexSymbolFromTVsymbol('1000SHIBUSDT'))
# print("('cheems'))", fn_phemexSymbolFromTVsymbol('cheems'))
# print("('1000SHIBUSDT.P'))", fn_phemexSymbolFromTVsymbol('1000SHIBUSDT.P'))
# print("('shib'))", fn_phemexSymbolFromTVsymbol('shib'))
# print("('1000shib'))", fn_phemexSymbolFromTVsymbol('shib'))
# print("('100JASMY'))", fn_phemexSymbolFromTVsymbol('100JASMY'))
# print("('JASMY'))", fn_phemexSymbolFromTVsymbol('JASMY'))
# print("('vet'))", fn_phemexSymbolFromTVsymbol('vet'))
# print("('ankr'))", fn_phemexSymbolFromTVsymbol('ankr'))
# print("('lever'))", fn_phemexSymbolFromTVsymbol('lever'))
# print("('btc'))", fn_phemexSymbolFromTVsymbol('btc'))
# print("('eth'))", fn_phemexSymbolFromTVsymbol('eth'))
# print('ubtcUSDT', fn_phemexSymbolFromTVsymbol('ubtcUSDT'))
# print('UbtcUSDT', fn_phemexSymbolFromTVsymbol('UbtcUSDT'))
# print('omUSDT'  , fn_phemexSymbolFromTVsymbol('omUSDT'))
# print('omU'     , fn_phemexSymbolFromTVsymbol('omU'))
# print('omu'     , fn_phemexSymbolFromTVsymbol('omu'))
# print('GRTUSDT'     , fn_phemexSymbolFromTVsymbol('GRTUSDT'))
# print('om'     , fn_phemexSymbolFromTVsymbol('om'))
# print('ladys'  , fn_phemexSymbolFromTVsymbol('ladys'))
# print('id'  , fn_phemexSymbolFromTVsymbol('id'))
# print('dusk'  , fn_phemexSymbolFromTVsymbol('dUsk'))
# print('PYTHUSDT.P'  , fn_phemexSymbolFromTVsymbol('PYTHUSDT.P'))
# print('mubarak.P:::'  , fn_phemexSymbolFromTVsymbol('mUbarak'))
# print('PHEMEX:u10000000AIDOGEUSDT.P:::'  , fn_phemexSymbolFromTVsymbol('PHEMEX:u10000000AIDOGEUSDT.P'))
# print('PHEMEX:10000000AIDOGEUSDT.P:::'  , fn_phemexSymbolFromTVsymbol('PHEMEX:10000000AIDOGEUSDT.P'))


#endregion

#region: fn_intialAndMaintMargin
# get initialMargin and maintenanceMargin which is used in liq and lev formulas
# see scratch_fns_phemexSymbol_contractSize.py
# now that maxLeverage comes from maxOpenPosLeverage and fn_optimalLeverage had
# already been deprecated when we switched from isolated to margin, this fn is
# DEP (so I added DEP to catch if it still gets called somewhere) and I'm 
# creating a new one just for the maxLeverage, fn_maxLeverage-->now I feel like
# joining fn_maxLeverage and fn_contractSize
#endregion
def fn_intialAndMaintMargin_DEP(symbol):
    json_phemex = requests.get(phemexEndpoint).json()
    risklimitS = json_phemex["data"]['riskLimitsV2']
    counter = 0
    for risklimit in risklimitS:
        if risklimit.get('symbol') == symbol:
            symbol            = risklimit.get('symbol')
            initialMargin     = float(risklimit['riskLimits'][0].get('initialMarginRr'))
            maintenanceMargin = float(risklimit['riskLimits'][0].get('maintenanceMarginRr'))
            maxLeverage       = 1/initialMargin# added to dict to use in scratch_getContractSize.py
            # maxLeverage       = 'use maxOpenPosLeverage, see onenote'
            dict_intialAndMaintMargin = {
                                        "symbol": symbol,
                                        "initialMargin": initialMargin,
                                        "maintenanceMargin": maintenanceMargin,
                                        "maxLeverage": maxLeverage
                                        }
            break
        else:
            dict_intialAndMaintMargin = f"{counter}. (last one: {risklimit.get('symbol')}))  {symbol} returned jack shit"
        counter += 1
    return dict_intialAndMaintMargin
# print('maxLeverage_from_fn_intialAndMaintMargin::', fn_intialAndMaintMargin('ATOMUSDT').get('maxLeverage'))

def fn_maxLeverage(symbolPhemex):
    json_phemex = requests.get(phemexEndpointNewer).json()
    contractSize = 'error 43'
    for product in json_phemex["data"]["perpProductsV2"]:
        if (
            product.get("symbol")         == symbolPhemex  and
            product.get("type")           == "PerpetualV2" and
            product.get("settleCurrency") == "USDT"        and
            product.get("quoteCurrency")  == "USDT"        and
            product.get("status")         == "Listed"
           ):
            maxLeverage = product.get("maxOpenPosLeverage")
    return maxLeverage 
# print("fn_maxLeverage('REEFUSDT'):::", type(fn_maxLeverage('REEFUSDT')))

# from scratch_getContractSize.py (originally in myFunctions.py)
# tl;dr: what the om is for this coin (more: scratch_getContractSize.py)   
def fn_contractSize(symbolPhemex):
    json_phemex = requests.get(phemexEndpointNewer).json()
    contractSize = 'error 42'
    for product in json_phemex["data"]["perpProductsV2"]:
        if (
            product.get("symbol")         == symbolPhemex  and
            product.get("type")           == "PerpetualV2" and
            product.get("settleCurrency") == "USDT"        and
            product.get("quoteCurrency")  == "USDT"        and
            product.get("status")         == "Listed"
               ):
            contractSize = float(product.get("qtyStepSize"))
    return contractSize 
# print("fn_contractSize('BTCUSDT'):::", fn_contractSize('BTCUSDT'))

#region: fn_optimalLeverage
# get optimal leverage given entry and SL (from scratch_LIQ.py)
# (for max leverage see fn_intialAndMaintMargin(symbol))
# leverage =  1 / (   1 + maintMargin -( (99% of SL * (contracts*contractSize)) / ( contractSize * entry))   )
# I believe I stopped using this because I switched from isolated to cross. You 
# can find it in main_original.py and certainly older versions of main.py

##def fn_optimalLeverage(symbolPhemex, entry, sl):    
##    # symbolPhemex  = fn_phemexSymbolFromTVsymbol(tv_ticker)
##    entry = float(entry)
##    sl    = float(sl)
##
##    dict_margins  = fn_intialAndMaintMargin(symbolPhemex)
##    initialMargin = dict_margins.get('initialMargin')
##    maintMargin   = dict_margins.get('maintenanceMargin')
##    contractSize  = fn_contractSize(symbolPhemex)
##    contractQty   = fn_contractQty()
##    value         = contractSize * entry * contractQty
##    leverage    = 1/initialMargin# for original LIQ (for debug)
##
##    # long~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
##    if entry > sl:
##        pushedOutLIQ = sl * 0.990 # see sheets:"crypo-0.995"
##        optimalLev = 1 / (  1  + maintMargin - ( (pushedOutLIQ * (contractQty * contractSize)) / value )  )
##
##        # for original LIQ (for debug)
##        liqValue = value + value * maintMargin - (value /leverage)
##        originalLIQ = liqValue /(contractQty * contractSize )#repeats but has to stay here because liqValue gets redefined below
##        # for new LIQ (for debug)
##        leverage = optimalLev
##        liqValue = value + value * maintMargin - (value /leverage)
##    # short ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
##    else:
##        pushedOutLIQ = sl * 1.010
##        optimalLev = 1 / (  -1 + maintMargin + ( (pushedOutLIQ * (contractQty * contractSize)) / value )  )
##
##        # for original LIQ (for debug)
##        liqValue = value - value * maintMargin + (value /leverage)
##        originalLIQ = liqValue /(contractQty * contractSize )
##        # for new LIQ (for debug)
##        leverage = optimalLev
##        liqValue = value - value * maintMargin + (value /leverage)
##    
##    newLIQ = liqValue /(contractQty * contractSize )# for new LIQ (for debug)
##
##    # optimalLev can't greater than maxLeverage
##    maxLev = 1/initialMargin
##    if optimalLev < maxLev:
##        newLev = math.floor(optimalLev)
##    else:
##        newLev = maxLev
##    dict_optimalLev_oldLIQ = {
##                              "optimalLev": optimalLev, 
##                              "oldLIQ": originalLIQ, 
##                              "newLIQ": newLIQ,
##                              "newLev": newLev,
##                              "marginUsedInstead": False
##                             }
##
##    return dict_optimalLev_oldLIQ
#endregion
# texting myself ordercreate errors
def send_simple_message(subject, body):
    API_key      = '17d3684db5c09e444411ccf98ef82e47-18e06deb-9ef5a85b'
    domain       = 'sandbox79d01c2d2ad141c884df89fceaae65df.mailgun.org'
    API_base_URL = f'https://api.mailgun.net/v3/{domain}/messages'

    # Authorized_Recipient_1 = "trader@oonzi.com"
    Authorized_Recipient_1 = "tbilbao@gmail.com"
    Authorized_Recipient_2 = "6179708111@tmomail.net"

    return requests.post(
        API_base_URL,
        auth=("api", API_key),
        data={
            "from"   : f'Excited User <mailgun@{domain}>',
            "to"     : [Authorized_Recipient_1, Authorized_Recipient_2],
            "subject": subject,
            "text"   : body,
            }
        )
# print(send_simple_message('this subject to tb@g and gv', 'this body2'))

def fn_liveSymbols(convertToCoinName=False):
    json_phemex = requests.get(phemexEndpoint).json()
    list_liveCoins = []
    counter = 1
    for product in json_phemex["data"]["products"]:
        symbolPhemex   = product.get("symbol")
        settleCurrency = product.get("settleCurrency")
        status         = product.get("status")   

        if (
            settleCurrency == "USD"    and
            status         == "Listed"
            ):
            counter += 1
            if convertToCoinName:
                thisCoin = symbolPhemex.replace('USD', '').replace('u', '')
            else:
                thisCoin = symbolPhemex
            list_liveCoins.append(thisCoin)
    return list_liveCoins
# print(fn_liveSymbols())
# print(len(fn_liveSymbols()))
# print(fn_liveSymbols(True))

def fn_liveSymbolsUSDT():
    json_phemex = requests.get(phemexEndpointNewer).json()
    list_liveCoins = []
    for product in json_phemex['data']['perpProductsV2']:        
        list_liveCoins.append(product['symbol'])
    return list_liveCoins
# print(fn_liveSymbolsUSDT())
# print(len(fn_liveSymbolsUSDT()))

# convert from '2022-10-28T15:05:32+00:00' to 221028_1505 (for boxes)
def fn_nameFromDate(dateString):
    boxNameFromDateEntry = (dateString[2:4] + 
                            dateString[5:7] + 
                            dateString[8:10] + 
                            '_' +
                            dateString[11:13] + 
                            dateString[14:16] )
    return boxNameFromDateEntry 

# taking the coin and strat from the signal, get the TP, SL and subAcct from 
# tb_aotp_all_v2 on elephant, if available, otherwise, return each with None
# def fn_get_tp_sl_subAcct(coin, strat):
# prolly won't use this if exec() is gonna work


# on longs, the bandUpper is the first number, the TP, which is hit when going up , : 
# the TP is the first number, regardless of whether long or short (the strat name format stays the same)
#     trio_long_ggg_3_7_OCEANUSDT  trio_long_ggg_TP_SL_...
#     quad_short_rrrr_2_8_AAVEUSDT quad_short_rrrr_TP_SL_...
# tp/sl better with high/low instead of close, so added them
def fn_bandUpperLower(upperLower, side, close, high, low, atr, TP, SL):
    if upperLower == 'upper':
        # on longs, the bandUPPER is the FIRST number, the TP, which is hit when going up
        if side == 'long':
            bandUpper = high + atr * TP
        # on shorts, the bandUPPER is the SECOND number, the SL, which is also hit when going up
        elif side == 'short':
            bandUpper = high + atr * SL
        else:
            bandUpper = 'bad request for "side"'
        return bandUpper
    elif upperLower == 'lower':
        # on longs, the bandLOWER is the SECOND number, the SL, which is hit when going down
        if side == 'long':
            bandLower = low - atr * SL
        # on shorts, the bandLOWER is the FIRST number, the TP, which is hit when going DOWN
        elif side == 'short':
            bandLower = low - atr * TP
        else:
            bandLower = 'bad request for "side"'
        return bandLower
    else:
        return 'bad request for "upperLower"' 

# ABORT - just do directly like in scratch_update.py, so you don't have to import this file, which defeats the purpose
# see ordersCreating\gcf_aotp_test\includes\scratch_pathAbove.py
# from pathlib import Path
# def fn_getAnyPath(path_commonAncestor, path_remainingFilepath): 
    # if path_commonAncestor == 'parent':
        # path_commonAncestor = Path(__file__).resolve().parent
    # if path_commonAncestor == 'grandparent':
        # path_commonAncestor = Path(__file__).resolve().parent.parent
    # if path_commonAncestor == 'greatGrandparent':
        # path_commonAncestor = Path(__file__).resolve().parent.parent.parent
    # path_full = path_commonAncestor / path_remainingFilepath
    # return path_full

# atr and close for manual order to main.py
# moved to myFunctions because it's not needed at gcf
