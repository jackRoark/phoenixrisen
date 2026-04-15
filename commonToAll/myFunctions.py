#region: functions not used in live~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# in file calling this, insert:
# import sys
# sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')-->no, use new, 
# better Path
# from myFunctions import *

# might also want to add this to the bottom so you can ctrl+clcik to open the 
# json file:
# printed1 = fn_jsonResultsToFile("balance", balance, True, False, False)
# print("printed:: balance: ", printed1)
#endregion

import datetime
from datetime import timezone
import json
import re
import requests
# import pandas as pd
# import talib
phemexEndpointKlineLast = "https://api.phemex.com/exchange/public/md/v2/kline/last?symbol="
# from pathlib import Path
# import sys
# sys.path.append(str(Path(__file__).resolve().parents[1] / 'ordersCreating/gcf_aroon_v3'))
# from fns_misc import fn_phemexSymbolFromTVsymbol
# from supertrend-bot2/morePhemexOrderStuff/writeVariableValueOrJsonToFile.py

from decimal import Decimal, getcontext
getcontext().prec = 10  # Set precision to 10 (or adjust as needed)


def fn_jsonResultsToFile(nameForFile, theData, inboundIsJSON=True, appendDateSuffix=True, sort_keys=True):

    thisNow = datetime.datetime.now()
    if inboundIsJSON:
        ext = '.json'
    else:
        ext = '.txt'
    if appendDateSuffix:
        spacetime = "_" + thisNow.strftime('%y%m%d_%H%M') 
    else:
        spacetime = ""

    thisDirectory = "D:/_/gitRepos/phoenixRisen/jsonReturned/"
    thisFileName  = thisDirectory + nameForFile + spacetime + ext
    # inboundIsJSON = True

    # from _ttps://stackoverflow.com/questions/12309269/how-do-i-write-json-data-to-a-file
    with open(thisFileName, 'w', encoding='utf-8') as f:
        if inboundIsJSON:
            json.dump(theData, f, ensure_ascii=False, indent=4, sort_keys=sort_keys)
        else:
            f.write(theData)
    return thisFileName


def fn_decimalize(string, decimalPlaces, descale=False):
    if string is not None:
        try:
            floated     = float(string)
            if descale:
                descaled = floated/10000
                rounded  = round(descaled, decimalPlaces)
            else:
                rounded  = round(floated, decimalPlaces)
            
            zeros = f'.{decimalPlaces}f'                        
            decimalized = float(f'{rounded:,{zeros}}')            

            return decimalized

        except ValueError:
            return "nope"
    else:
        return "none"


# see jupyter: epoch to hhmm ss milli micro #nano; rquests url json
# used in signals_aa.py
def fn_timeMicro(epochNanoseconds, range="hourToMicroseconds"):
    if epochNanoseconds is not None:
        if len(epochNanoseconds) != 19:
            return len(epochNanoseconds)
        else:
            integer   = int(epochNanoseconds)
            seconds   = integer / 1e9
            parsed    = datetime.datetime.fromtimestamp(seconds)

            jsonText = requests.get("https://worldtimeapi.org/api/timezone/America/New_York").text
            strLoaded = json.loads(jsonText)
            daylightSavingsTime = strLoaded.get('dst')
            
            if daylightSavingsTime:
                utc = parsed + datetime.timedelta(hours=4)
            else:
                utc = parsed + datetime.timedelta(hours=5)

            if range == "hourToMicroseconds":
                formatted = utc.strftime('%H%M_%S_%f')
            elif range == "monthToSeconds":
                formatted = utc.strftime('%m%d_%H%M_%S')
            else:
                formatted = "help"

            return formatted
    else:
        return "none"

#region: old contractSize
# from scratch_getContractSize.py
# left here for backward compatability but this was moved to fns_misc.py because
# it will now be needed to calculate leverage
# def fn_contractSize(coin):
#     json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()

#     for product in json_phemex["data"]["products"]:
#         if (
#             coin.upper() in product.get("symbol")  and
#             product.get("settleCurrency") == "USD"
#            ):
#             contractSize = product.get("contractSize")
#     return contractSize

# convert to/from epoch/iso-----(from time.py)----------------------------------
# spacetime can be iso like this: "2024-01-14 00:00:00", "2024-01-14" or epoch
# like this: 1705074013260 [13], 1704284194646048267 [19]
# force it to stay in UTC with ', tz=timezone.utc' 
# epoch returns milli
# added: return now in epoch (later return now in iso?)
#endregion
def fn_epochIso(spacetime):
    # convert to str for len tests
    str_spacetime = str(spacetime)
    # iso to epoch
    if str_spacetime[4] == '-':
        if len(str_spacetime) == 19:
            str_spacetime = str_spacetime + '+00:00'
        elif len(str_spacetime) == 10:
            str_spacetime = str_spacetime + ' 00:00:00+00:00'
        else:
            return 'error in iso'
        # return int(datetime.datetime.fromisoformat(spacetime).timestamp()* 1e3)
        return int(datetime.datetime.strptime(str_spacetime,'%Y-%m-%d %H:%M:%S+00:00').replace(tzinfo=timezone.utc).timestamp() * 1e3)
    elif str_spacetime[6] == '_':
        return int(datetime.datetime.strptime(str_spacetime,'%y%m%d_%H%M').replace(tzinfo=timezone.utc).timestamp() * 1e3)
    # 'now' in epochMilli 
    elif str_spacetime == 'now_epoch':
        # Status: Recommended approach in modern Python (Python 3.5+) (vs. datetime.utcnow())
        # https://x.com/i/grok?conversation=1917844752134975503
        return int(datetime.datetime.now(timezone.utc).timestamp())
    # 'now' in iso 
    elif str_spacetime == 'now_iso':
        return datetime.datetime.now(timezone.utc)
    # 'now' in YYMMDD_HHMM 
    elif str_spacetime == 'now_okada':
        return datetime.datetime.now(timezone.utc).strftime('%y%m%d_%H%M')
    # epoch10 to iso
    elif len(str_spacetime) == 10:
        return datetime.datetime.fromtimestamp(int(spacetime)/ 1e0, tz=timezone.utc)
    # epoch13 to iso
    elif len(str_spacetime) == 13:
        return datetime.datetime.fromtimestamp(int(spacetime)/ 1e3, tz=timezone.utc)
    # epoch19 to iso
    elif len(str_spacetime) == 19:
        return datetime.datetime.fromtimestamp(int(spacetime)/ 1e9, tz=timezone.utc)
    else:
        return f'errorrrr in epoch::{spacetime}::::'

    pass     
#region: examples
if __name__ == "__main__":
    # print('1754681902273385311', fn_epochIso(1754681902273385311))
    # print('1754681899', fn_epochIso(1754681899))
    print('1770477866731536732', fn_epochIso(1770477866731536732))
    print('1755860319000', fn_epochIso(1755860319000))
    print('now_epoch::',  fn_epochIso('now_epoch'))
    print('now_iso::'  ,  type(fn_epochIso('now_iso')))
    print('now_okada::',  fn_epochIso('now_okada'))
# print(fn_epochIso(1746715000000))
# print('2025-05-08 14:25:00', fn_epochIso('2025-05-08 14:25:00'))
# print('1747612800000', fn_epochIso(1747612800000))
# print(fn_epochIso('2025-05-06 12:40:00'))
# print(type(fn_epochIso('2024-03-25')))
# print(fn_epochIso('2024-01-0'))
# print(fn_epochIso('2024-03-25'))

# print('supposed to be 10:45a')
# print(fn_epochIso(1706957114309767723))
# print(fn_epochIso('2024-02-03 10:45:14'))n
# print('list', fn_epochIso(1706041200)) # 1706041200,600 ASC
# print('last', fn_epochIso(1706340900)) # 1706340900,600 DESC
# print('1711434900', fn_epochIso(1711434900))
# print('transactTimeNs   ', fn_epochIso(1715760000010094271))
# print('lastTermEndTimeNs', '0')
# print('lastFundingTimeNs', fn_epochIso(1715760000000000000))
# print()
# print('transactTimeNs   ', fn_epochIso(1715760000010094271))
# print('lastTermEndTimeNs', fn_epochIso(1715122938203531180))
# print('lastFundingTimeNs', fn_epochIso(1715862607874))
# print(fn_epochIso('2025-02-26 00:00:00'))
# print(fn_epochIso('2025-06-28 16:31:17'))
# print('now in epoch', fn_epochIso('now_epoch'))
# print('now in iso', fn_epochIso('now_iso'))
# print('250519_0000', fn_epochIso('250519_0010'))
# print('now_okada', fn_epochIso('now_okada'))

#endregion

# atr and close for manual order to main.py
# moved here from misc because it's not needed at gcf. this is for local manual
def fn_atrClose(coin, str_numberOfKlines='500', str_resolution='600', timeperiod=14):
    print('coin for atr::', coin)
    # symbolPhemex = fn_phemexSymbolFromTVsymbol(coin)
    symbolPhemex = coin # it's already coming in as symbolPhemex
    # print('symbolPhemex:::', symbolPhemex)
    urlLast = phemexEndpointKlineLast + symbolPhemex + '&limit=' + str_numberOfKlines + '&resolution=' + str_resolution
    response = requests.get(urlLast).json()
    # print('response:::', response)
    list_5minKlines = response['data']['rows']
    df_ohlc = pd.DataFrame(list_5minKlines, columns = [
                                                        'timestamp',
                                                        'interval',
                                                        'last_close',
                                                        'open',
                                                        'high',
                                                        'low',
                                                        'close',
                                                        'volume',
                                                        'turnover',
                                                        'symbol'
                                                        ]).sort_values(['timestamp'], ascending=[True])
    high      = df_ohlc['high']
    low       = df_ohlc['low']
    close     = df_ohlc['close']
    timestamp = df_ohlc['timestamp']
    real = talib.ATR(high, low, close, timeperiod=timeperiod)
    atr   = real.iloc[-1]
    close = close.iloc[-1]
    timestamp = timestamp.iloc[-1]
    high = high.iloc[-1]
    low  = low.iloc[-1]
    json_atrClose = {'atr': atr, 'close': float(close), 'timestamp': timestamp, 'high': high, 'low': low}
    return json_atrClose
# print(fn_atrClose('dUsk'))--->has to come it as phemex symbol

# for closedPNL_I.py============================================================
# (fixes from chatgpt)
# Ensure Consistent Decimal Precision
def calculate_pnl(trades: list) -> float:
    """
    Calculate the PNL for a fully closed position using the weighted average method.
    """
    # Separate opening and closing trades---------------------------------------
    opening_trades = [trade for trade in trades if trade['side'] == '2']  # Sell for short
    closing_trades = [trade for trade in trades if trade['side'] == '1']  # Buy for short

    # Calculate weighted average open price-------------------------------------
    open_total = sum(Decimal(trade['execQtyRq']) * Decimal(trade['execPriceRp']) for trade in opening_trades)
    open_size = sum(Decimal(trade['execQtyRq']) for trade in opening_trades)
    priceOpen = open_total / open_size

    # Calculate weighted average close price------------------------------------
    close_total = sum(Decimal(trade['execQtyRq']) * Decimal(trade['execPriceRp']) for trade in closing_trades)
    close_size = sum(Decimal(trade['execQtyRq']) for trade in closing_trades)
    priceClose = close_total / close_size

    # Calculate PNL without fees------------------------------------------------
    pnl = (priceOpen - priceClose) * close_size

    # Subtract fees-------------------------------------------------------------
    total_fees = sum(Decimal(trade['execFeeRv']) for trade in trades)
    realised_pnl = pnl - total_fees

    # Calculate ROI-------------------------------------------------------------
    # Make Sure total_investment is Not Zero
    # If total_investment is very small or zero, rounding artifacts might be exaggerated.
    # ✅ Guard Against Division by Zero
    total_investment = sum(Decimal(trade['execValueRv']) for trade in trades)
    if total_investment == 0:
        roi = Decimal("0.0000")  # Avoid div-by-zero errors
    else:
        # Even though Decimal avoids floating-point issues, it may still produce more digits than expected.
        # ✅ Use .quantize() for rounding
        roi = (realised_pnl / total_investment * 100 * 100).quantize(Decimal("0.01"))

    # Get timeOpen and timeClose
    timeOpen = min(trade['createdAt'] for trade in trades)  # Earliest trade
    timeClose = max(trade['createdAt'] for trade in trades)  # Latest trade

    # just noticed longs have opn/close prices reversed
    position_type = 'long' if trades[0]['posSide'] == '1' else 'short'
    if position_type == 'long':
        priceClose = open_total / open_size
        priceOpen  = close_total / close_size


    return {
        'realised_pnl': realised_pnl,
        'roi'         : roi,
        'timeOpen'    : timeOpen,
        'timeClose'   : timeClose,
        'priceOpen'   : priceOpen,
        'priceClose'  : priceClose
    }

# for clOrdID -- pass in 10-char epoch, get 4-char 
# https://copilot.microsoft.com/chats/HGfZs3FZRp72NNxoeFkLc
import hashlib
import base64

# generate 4-char random based on an int, like epoch (used in clOrdID)
def tiny4(n: int) -> str:
    h = hashlib.blake2s(str(n).encode(), digest_size=3).digest()  # 3 bytes = 24 bits
    s = base64.urlsafe_b64encode(h).decode().rstrip("=")
    return s[:4]  # force 4 chars
