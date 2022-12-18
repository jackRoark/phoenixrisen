'''from  execute_values.py and klineInsertLoop.py
implement execute_values in klineInsertLoop
functionalize
run like this:
D:\_\gitRepos\phoenixRisen>py -3.10 D:\_\gitRepos\phoenixRisen\ta\ohlcv\klineLoop__execute_values.py 
'''
from datetime import datetime as dt, timezone
from time import sleep
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
from fns_misc import *
from fn_firestoreInsert import *
import config_ta

# ccxt constants----------------------------------------------------------------
#region: foo
import ccxt
exchange = ccxt.phemex({
    # 'apiKey': config.API_KEY__PHEMEX,
    # 'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap',
        'enableRateLimit': True, #default
        'verbose': True
    }
})

#endregion
# psycopg2 constants------------------------------------------------------------
#region: foo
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

# other constants for the loop--------------------------------------------------
# str_startDate0 = '21.01.01 00:00:00.000' #this should be the UTC time you want to start...
str_startDate0 = '22.10.17 13:45:00.000'#2022-10-08T05:30:00.000Z			129 #this should be the UTC time you want to start...
# let's do above line dynamically from now on:
sql_getStartDate0 = '''

            
    SELECT 
        to_timestamp(in_spacetime/1000)
    FROM
        tb_ohlcv 
    WHERE
        in_spacetime > EXTRACT(EPOCH FROM TIMESTAMP 
           -- '2022-11-01 00:00:00.00-00') * 1000
            '2022-10-15 00:00:00.00-00') * 1000
    GROUP BY
        in_spacetime
    HAVING
        COUNT(in_spacetime) < 129  -->it won't be this anymore
    ORDER BY
        in_spacetime ASC
    LIMIT 1 ;
    '''
cursor.execute(sql_getStartDate0)
str_startDate0 = cursor.fetchone()[0]

# ep_startDate0  = int(dt.strptime(str_startDate0,'%y.%m.%d %H:%M:%S.%f').timestamp() * 1000)  
# ...so you gotta do this instead cuz the .timestamp() assume that your naive datetime 
# object is in local timezone. see SO 8777753
# ep_startDate0 = int(dt.strptime(str_startDate0,'%y.%m.%d %H:%M:%S.%f').replace(tzinfo=timezone.utc).timestamp() * 1000)  
# now it's coming as a datetime from sql query result
ep_startDate0 = int(str_startDate0.replace(tzinfo=timezone.utc).timestamp() * 1000)  
# ep_endDate    = int(dt.now().timestamp() * 1000)
ep_endDate    = int(dt.now().replace(tzinfo=timezone.utc).timestamp() * 1000)

# print(str_startDate0)
# print(ep_startDate0)
# print(ep_endDate   )
# quit()
# coins = ['eth', 'btc', 'fil', 'woo']
# coins = ['sol', 'xrp']
# coins = ['dot', 'dodo', 'xmr']
# coins = fn_listOfCoins()
# coinsLive = ['u100PEOPLE']#'sushi', 
# coins = fn_liveCoins()
list_liveSymbols = fn_liveSymbols()
# list_liveSymbols = ['SUSHIUSD', 'u100PEOPLEUSD']

# loop through each coin, reseting start date for each new coin=========================================================
for symbol in list_liveSymbols:
    ep_startDate = ep_startDate0
    coin = symbol.replace('USD', '').replace('u', '')
    print(
        f"next coin/symbol {symbol}/{coin}, {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}=========================================="
        )
    # fetch, then insert, a batch for every 2000-line batch (10k-mins-worth)============================================
    counter = 1
    while ep_startDate < ep_endDate:# and counter < 5
        # (fetch) kline variables```````````````````````````````````````````````
        # symbol    = thisSymbol
        timeframe = '5m'
        since     = ep_startDate 
        numberOfKlines = 2000 # 2000 * 5m = 10,000 min; /60 = 166 hrs 40 min (~7 days); so add 10k min to each loop
                              # which is 10k min * 60 sec * 1000 milli = 
        params = {}
        # print('vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv', counter)
        # print(f"fetch start :         <{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}> {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}")
        list_5minKlines = exchange.fetchOHLCV(symbol, timeframe, since, numberOfKlines, params)
        print(f'    symbol::{symbol} len ::{len(list_5minKlines)}')
        # print(list_5minKlines)
        # quit()

        # (insert) execute_values postgres variables ```````````````````````````
        sql_insertListOfLists = '''
                INSERT INTO tb_ohlcv(
                    in_spacetime, vc_coin, dp_open, dp_high, dp_low, dp_close, in_volume
                )VALUES
                   %s
                ON CONFLICT DO NOTHING;
                '''
        cur       = cursor
        sql       = sql_insertListOfLists # the injection-proof sql statement
        argslist  = list_5minKlines       # the values
        page_size = numberOfKlines        # page_size = how many rows to put in VALUES of the INSERT statement
        template  = "(%s, %s, %s, %s, %s, %s, %s)"
        # template = "( %(in_spacetime)s,  AsIs('asfd'),  %(dp_open)s,  %(dp_high)s,  %(dp_low)s,  %(dp_close)s,  %(in_volume)s)"
                #   "(     %(id)s, %(f1)s, 42)"

        # print(f"execute_values start: <{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}> {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}")
        # psycopg2.extras.execute_values(cur, sql, argslist, template=None, page_size=100, fetch=False)        
        # execute_values(cur, sql, argslist) #least required (I added addtionalColumnValue)
        execute_values(cur, sql, argslist, template, 5, False, coin)

        connection.commit()
        # print(f"execute_values end  : <{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}> {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}")
        
        # 2000 * 5m = 10,000 min; /60 = 166 hrs 40 min (~7 days); so add 10k min to each loop
        # which is 10k min * 60 sec * 1000 milli = 
        # dateadd (+10,000 min (2,000 lines @ 5 min))```````````````````````````
        # 10,000 min = 600 million milliseconds (10,000 min * 60 sec * 1000 ms); that's what we're adding
        # lines2000 = 10000 * 60 * 1000 ----old
        linesToAdd = numberOfKlines * 5 * 60 * 1000
        # ep_startDate = ep_startDate + lines2000 ----old
        ep_startDate = ep_startDate + linesToAdd
        print(f"7 s, after increment <{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}> {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}")
        sleep(7)
        # print(f".6 sec done waiting   <{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}> {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}")
        
        # print('^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^')
        counter += 1


print(
    f"done: {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}=========================================="
    )