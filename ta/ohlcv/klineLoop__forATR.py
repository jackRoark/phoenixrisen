
from datetime import datetime as dt, timezone
import pandas as pd
# pd.options.display.float_format = '{:,.4f}'.format


from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2')) # fns_misc
from fns_misc import *

thisSymbol = fn_phemexSymbolFromTVsymbol('ftm')                     #|||||
print('thisSymbol:::', thisSymbol)



str_startDate0 = '2024-02-01 00:00:00+00:00'                             #||||||                                     
# see ta\ohlcv\epochUTC.py                                   
epochSeconds10digit_startDate = int(dt.strptime(str_startDate0,'%Y-%m-%d %H:%M:00+00:00').replace(tzinfo=timezone.utc).timestamp())
# end date ---------------------------------------------------------------------
epochSeconds10digit_startDate  = int(dt.now(timezone.utc).timestamp()) - 15 * 10 * 60 # 15 candles, 10 min, 60 sec
epochSeconds10digit_now     = int(dt.now(timezone.utc).timestamp())


# job desciption ===============================================================
print("job desciption =================================================")
print("dateStart:::", dt.fromtimestamp(epochSeconds10digit_startDate, tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f'), epochSeconds10digit_startDate, flush=True)
print("dateEndNow::", dt.fromtimestamp(epochSeconds10digit_now      , tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f'), epochSeconds10digit_now      , flush=True)
print("job desciption end =============================================")


# for url params````````````````````````````````````````````````````````
endpoint     = 'https://api.phemex.com/exchange/public/md/v2/kline/list?symbol='
symbol       = thisSymbol
fromEpochSec = str(epochSeconds10digit_startDate)
toEpochSec   = str(epochSeconds10digit_now)
resolution   = str(600) # 10 min * 60 sec
url          = endpoint + symbol + '&from=' + fromEpochSec + '&to=' + toEpochSec + '&resolution=' + resolution
print(url)
try:
    response = requests.get(url).json()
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
    print(df_ohlc)


except Exception as e:
    thisErrorMessage = str(e)
    print(
            f'    **********************************************************************************************************************\n'
            f'    *** {thisErrorMessage} ***********************************************************************************************\n'
            f'    **********************************************************************************************************************'
            )
# https://api.phemex.com/exchange/public/md/v2/kline/list?symbol=XLMUSDT&from=1706341800&to=1706641800&resolution=300
# https://api.phemex.com/exchange/public/md/v2/kline/list?symbol=FTMUSDT&from=1706041200&to=1706341200&resolution=300