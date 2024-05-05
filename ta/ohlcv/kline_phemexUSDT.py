# from ta\ohlcv\klineLoop__execute_values.py
# py -3.9 D:\_\gitRepos\phoenixRisen\ta\ohlcv\kline_phemexUSDT.py
# C:\Users\newye\AppData\Local\Programs\Python\Python39/python.exe (\ ok)
# D:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe   (/ ok)
# both python versions above have the version of psycopg2 that doesn't give the
# "not all arguments converted during string formatting" error (see 
# onenote:python pip install upgrade version)
# run like this from PS (use full paths):
# PS C:\WINDOWS\system32> d:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe d:/_/gitRepos/phoenixRisen/ta/ohlcv/kline_phemexUSDT.py
# run like this from cmd (can specify path/verion):
# C:\WINDOWS\system32>py -3.9 D:\_\gitRepos\phoenixRisen\ta\ohlcv\kline_phemexUSDT.py
from datetime import datetime as dt, timezone
from time import sleep
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_aroonHTFs_v2')#for fns_misc, fn_liveSymbols(
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')#for config_ta, psycopg2 connection
from fns_misc import *
import config_ta

#region: psycopg2 constants-----------------------------------------------------
import psycopg2
from psycopg2.extras import execute_values
connection = psycopg2.connect(
    user     = config_ta.DB_USER,
    password = config_ta.DB_PASS,
    host     = config_ta.DB_HOST,
    port     = config_ta.DB_PORT,
    database = config_ta.DB_NAME
)
cursor = connection.cursor()
#endregion

# dates to get ohlcv for ===============================================================================================
# start date -------------------------------------------------------------------
# dynamic*, from sql each time...(comment out second str_startDate0) *just gets most current-2--no checks are done.
f = open("D:/_/gitRepos/phoenixRisen/ta/ohlcv/groupDate.pgsql")
psSql_selectStartDate = f.read()
f.close()
sql_getStartDate0 = psSql_selectStartDate
cursor.execute(sql_getStartDate0)
dt_startDate0  = cursor.fetchone()[0]
str_startDate0 = str(dt_startDate0)                                                             
# ...or manually (uncomment second str_startDate0 below)
# str_startDate0 = '2024-03-26 06:40:00+00:00'                             #||||||                                     
# see ta\ohlcv\epochUTC.py                                   
epochSeconds10digit_startDate = int(dt.strptime(str_startDate0,'%Y-%m-%d %H:%M:00+00:00').replace(tzinfo=timezone.utc).timestamp())
# end date ---------------------------------------------------------------------
# manually...(comment out second epochSeconds10digit_endDate)
# end date is only being used for my while statement. the end date to pass to ccxt/kucoin is calculated later, below
str_endDate0 = '2024-03-26 06:40:00+00:00'
# see ta\ohlcv\epochUTC.py                                   
epochSeconds10digit_endDate = int(dt.strptime(str_endDate0,'%Y-%m-%d %H:%M:00+00:00').replace(tzinfo=timezone.utc).timestamp())   
# print("epochSeconds10digit_endDate:::", epochSeconds10digit_endDate)
# ...or now(), converted to utc...(uncomment second epoch_endDate below)
epochSeconds10digit_now     = int(dt.now(timezone.utc).timestamp())
epochSeconds10digit_endDate = epochSeconds10digit_now                   #||||||| 
# print("epochSeconds10digit_endDate222:::", epochSeconds10digit_endDate)
# quit()a
# coins to get ohlcv for ===============================================================================================
list_phemexUSDT = fn_liveSymbolsUSDT()
# list_phemexUSDT = [
# 'BEAMUSDT',
# 'KASUSDT', 
# 'APIUSDT',
# 'API3USDT'
# ]
# job desciption ===============================================================
print("job desciption =================================================")
# back to formatted, keeping utc. see bottom of https://blog.ganssle.io/articles/2019/11/utcnow.html
print("dateStart::", dt.fromtimestamp(epochSeconds10digit_startDate, tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f'), epochSeconds10digit_startDate, flush=True)
print("dateEnd  ::", dt.fromtimestamp(epochSeconds10digit_endDate  , tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f'), epochSeconds10digit_endDate  , flush=True)
print("coinList", list_phemexUSDT, flush=True)
print("job desciption end =============================================")

counter = 1
# loop through each coin, reseting start date for each new coin=========================================================
for symbol in list_phemexUSDT:
    whileLoop_startDateSeconds = epochSeconds10digit_startDate
    whileLoop_endDateSeconds   = epochSeconds10digit_endDate
    print(
        f"vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv {counter}/{len(list_phemexUSDT)}\n"
        f"next coin/symbol {symbol}, now:{dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}"
        )
    # fetch, then insert, a batch for every 2000-line batch (10k-mins-worth)============================================
    counterB = 1
    while whileLoop_startDateSeconds < whileLoop_endDateSeconds:# and counter < 5
        # prepare kline variables```````````````````````````````````````````````
        dateStartSeconds = whileLoop_startDateSeconds 
        numberOfKlines   = 4 
        dateEndSeconds   = dateStartSeconds + 5 * 60 * numberOfKlines
        # if end date is greater than now, make now the end date, or api will return "{"code":30000,"msg":"Please double 
        # check input arguments","data":null}"
        if dateEndSeconds > epochSeconds10digit_now:
            dateEndSeconds = epochSeconds10digit_now
        # for url params````````````````````````````````````````````````````````
        endpoint     = 'https://api.phemex.com/exchange/public/md/v2/kline/list?symbol='
        symbol       = symbol
        fromEpochSec = str(dateStartSeconds)
        toEpochSec   = str(dateEndSeconds)
        resolution   = str(300)
        url          = endpoint + symbol + '&from=' + fromEpochSec + '&to=' + toEpochSec + '&resolution=' + resolution
        print(f"\n"  
              f"    now        :{dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')} -- {symbol}/{len(list_phemexUSDT)} -- {counterB}                                                             \n"
              f"    fetch start:{dt.fromtimestamp(whileLoop_startDateSeconds, tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f')}                                                         \n"
              f"    fetch end  :{dt.fromtimestamp(whileLoop_endDateSeconds  , tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f')}                                                         \n"
              f"    batch start:{dt.fromtimestamp(dateStartSeconds          , tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f')} ({dateStartSeconds} -       )                           \n"
              f"    batch end  :{dt.fromtimestamp(dateEndSeconds            , tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f')} ({dateEndSeconds  } = {dateEndSeconds-dateStartSeconds})\n"
              f"    url        :{url}"
              )

        ### # list_5minKlines = exchange.fetchOHLCV(symbol=symbol, params=params)
        ### response = requests.get(url).json()
        ### list_5minKlines = response['data']['rows']
        ### print(f"    howManyKlines:{len(list_5minKlines)} returned in response")
        ### # print(list_5minKlines)
        


        try:
            response = requests.get(url).json()
            list_5minKlines = response['data']['rows']
            print(f"    howManyKlines:{len(list_5minKlines)} returned in response")
            print("list_5minKlines:::", list_5minKlines)

            # (insert) execute_values postgres variables ```````````````````````````
            sql_insertListOfLists = '''
                            INSERT INTO tb_ohlcv_phemex_usdt(
                -- "rows": [[<timestamp> , <interval> , <last_close>, <open>   , <high>    , <low>    , <close> , <volume>  , <turnover>]  , symbol
                --            1676545800 , 300        , '24631'     , '24633.2', '24637.9' , '24567.8', '24569' , '28.356'  , '697309.6178', 'BTCUSDT'],
                                in_spacetime, in_interval, dp_lastclose, dp_open  , dp_high   , dp_low   , dp_close, dp_volume , dp_turnover  , vc_symbol
                            )VALUES
                            %s
                            ON CONFLICT DO NOTHING;
                            '''
            cur       = cursor
            sql       = sql_insertListOfLists # the injection-proof sql statement
            argslist  = list_5minKlines       # the values
            page_size = numberOfKlines        # page_size = how many rows to put in VALUES of the INSERT statement-->all of 
                                            # it, no?
            template  = "(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            execute_values(cur=cur, sql=sql, argslist=argslist, template=template, page_size=page_size, fetch=False)
            connection.commit()

        except Exception as e:
            thisErrorMessage = str(e)
            print(
                    f'    **********************************************************************************************************************\n'
                    f'    *** {thisErrorMessage} ***********************************************************************************************\n'
                    f'    **********************************************************************************************************************'
                    )



        # how many seconds to add to the next epochSecondsStartDate:
        #     each kline is 5 min, * 60 sec, = the amount of seconds per kline (300)
        #     we want numberOfKlines, so numberOfKlines * 300 = 300000
        secondsToAdd = numberOfKlines * 5 * 60 # numberOfKlines * 5 m * 60 s (how many seconds to add to the unix date)
        whileLoop_startDateSeconds = whileLoop_startDateSeconds + secondsToAdd + (5 * 60)
        print(f"    waiting 2s, then next try will be (if whileLoop_startDateSeconds < whileLoop_endDateSeconds):\n"
              f"    whileLoop_startDateSeconds::{dt.fromtimestamp(whileLoop_startDateSeconds, tz=timezone.utc)} utc:{whileLoop_startDateSeconds} - \n"
              f"    whileLoop_endDateSeconds::::{dt.fromtimestamp(whileLoop_endDateSeconds  , tz=timezone.utc)} utc:{whileLoop_endDateSeconds  } = {whileLoop_endDateSeconds-whileLoop_startDateSeconds}"
              )
        sleep(1)
        counterB += 1
    counter += 1

print(
    f"done: {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}=========================================="
    )
    