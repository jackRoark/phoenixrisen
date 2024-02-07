
from datetime import datetime as dt, timezone
import pandas as pd
# pd.options.display.float_format = '{:,.4f}'.format


from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2')) # fns_misc
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll')) # fn_epochIso
from fns_misc import *
from myFunctions import *

thisSymbol = fn_phemexSymbolFromTVsymbol('grt')                     #|||||
print('thisSymbol:::', thisSymbol)


# start/end date ---------------------------------------------------------------
# end date first:
epochSeconds10digit_now = int(dt.now(timezone.utc).timestamp())
# subtract from end date to get start date
interval        = 10 * 60 # 10-min candles (minutes * seconds)
# the period + 1 outside the range + 1 for current candle which isn't done yet(?)
# -->need a lot more for it to match tradingview-->oh, because the very first one in
# the period needs a period of its own-->no, more still
numberOfKlines  = 14 + 1 + 1 + 100 # random
secondsToGoBack = numberOfKlines * interval
# the number of bars, in seconds, should be subtracted from end date
epochSeconds10digit_startDate = epochSeconds10digit_now - secondsToGoBack
str_numberOfKlines = '500' # 5,10, 50, 100, 500, 1000


## # job desciption ===============================================================
## print("job desciption =================================================")
## print("dateStart:::", dt.fromtimestamp(epochSeconds10digit_startDate, tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f'), epochSeconds10digit_startDate, flush=True)
## print("dateEndNow::", dt.fromtimestamp(epochSeconds10digit_now      , tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f'), epochSeconds10digit_now      , flush=True)
## print("job desciption end =============================================")


# for url params````````````````````````````````````````````````````````
endpoint     = 'https://api.phemex.com/exchange/public/md/v2/kline/list?symbol='
endpointLast = 'https://api.phemex.com/exchange/public/md/v2/kline/last?symbol='
symbol       = thisSymbol
fromEpochSec = str(epochSeconds10digit_startDate)
toEpochSec   = str(epochSeconds10digit_now)
resolution   = str(interval) # 10 min * 60 sec
url          = endpoint     + symbol + '&from='  + fromEpochSec + '&to=' + toEpochSec + '&resolution=' + resolution
urlLast      = endpointLast + symbol + '&limit=' + str_numberOfKlines                 + '&resolution=' + resolution
print('list:::', url)     # ASC  !!!
print('last:::', urlLast) # DESC !!! 
# quit()
try:
    response = requests.get(url).json()
    # response = requests.get(urlLast).json()
    list_5minKlines = response['data']['rows']
    print(f"    howManyKlines:{len(list_5minKlines)} returned in response")
    # print("list_5minKlines:::", list_5minKlines)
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
                                                        ])
    for index, row in df_ohlc.iterrows():
        print(index, row["timestamp"], fn_epochIso(row["timestamp"]), row['close'])
    thistimestpam = df_ohlc['timestamp'] 

except Exception as e:
    thisErrorMessage = str(e)
    print(f'errorMessage:::{thisErrorMessage}')
quit()
    
high  = df_ohlc['high']
low   = df_ohlc['low']
close = df_ohlc['close']

import talib
real = talib.ATR(high, low, close, timeperiod=14)
print(real.tail(5), close.tail(5))
print('1111111\n', real.tail(1), '2222222\n', close.tail(3), '333333\n', df_ohlc['low'].tail(1))

# SO 56288949
alone = df_ohlc['low'].tail(1).item()
allld = df_ohlc['close'].iloc[-1]
atr   = real
print()
print()
print('alone:::low:::', alone)
print(type(alone))
print()
print()
print('allld:::close:::', allld)
print('atr:::::::::::::', atr)
# print(type(allld))

## # 13         NaN  0.3589
## # 14    0.000900  0.3594
## # 15    0.000900  0.3586
## # 16    0.000900   0.358
## # 17    0.000886  0.3584
## # 18    0.000894  0.3586
## # 19    0.000880  0.3581
## # 20    0.000860  0.3581
# 888888888888888888888888888888888888888888888888888888888888888888888888888888
# 888888888888888888888888888888888888888888888888888888888888888888888888888888
# WAIT! you can you LAST
# https://github.com/phemex/phemex-api-docs/blob/master/Public-Hedged-Perpetual-API.md#querykline
#   GET /exchange/public/md/v2/kline/last?symbol=<symbol>&resolution=<resolution>&limit=<limit>
# https://api.phemex.com/exchange/public/md/v2/kline/last?symbol=ADAUSDT&resolution=300&limit=50
# 888888888888888888888888888888888888888888888888888888888888888888888888888888
# 888888888888888888888888888888888888888888888888888888888888888888888888888888