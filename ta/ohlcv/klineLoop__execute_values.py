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
        # 'verbose': True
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
# str_startDate0 = '22.10.01 00:00:00.000'#2022-10-08T05:30:00.000Z			129 #this should be the UTC time you want to start...
# let's do above line dynamically from now on: (but it still needs to be more dynamic, like counting days from whenvever
# to now, to use in having. see groupDate.pgsql and groupDate_numBars.pgsql)
sql_getStartDate0 = '''
    SELECT 
        to_timestamp(in_spacetime/1000)
    FROM
        tb_ohlcv 
    WHERE
        in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2022-09-01 00:00:00.00-00') * 1000
        AND
        in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2022-11-09 23:55:00.00-00') * 1000
    GROUP BY
        in_spacetime
    HAVING
        COUNT(in_spacetime) < 20160  -->it won't be this anymore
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
# list_liveSymbols = fn_liveSymbols()
list_liveSymbols = [
'u100TRYBUSD',
'CVCUSD',
'APTUSD',
'YFIIUSD',
'STGUSD',
'LITUSD',
'u1000LUNCUSD',
'u1000LEVERUSD',
'FLMUSD',
'u100ACHUSD',
'BANDUSD',
'u100SWEATUSD',
'SFPUSD',
'HNTUSD',
'LDOUSD',
'CTKUSD',
'u1000SPELLUSD',
'YGGUSD',
'FOOTBALLUSD',
'PROSUSD',
'u100ROSEUSD',
'FLUXUSD',
'OPUSD',
'API3USD',
'GTCUSD',
'ALPHAUSD',
]
list_liveSymbols_omit = [
'u100TRYBUSD',
'CVCUSD',
'BANDUSD']
list_liveSymbols_final = [symbol for symbol in list_liveSymbols if symbol not in list_liveSymbols_omit]
counter = 1
# loop through each coin, reseting start date for each new coin=========================================================
for symbol in list_liveSymbols_final:
    ep_startDate = ep_startDate0
    coin = symbol.replace('USD', '').replace('u', '')
    print(
        f"vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv {counter}/{len(list_liveSymbols)}\n"
        f"next coin/symbol {symbol}/{coin}, now:{dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}"
        )
    # fetch, then insert, a batch for every 2000-line batch (10k-mins-worth)============================================
    while ep_startDate < ep_endDate:# and counter < 5
        # (fetch) kline variables```````````````````````````````````````````````
        # symbol    = thisSymbol
        timeframe = '5m'
        since     = ep_startDate 
        numberOfKlines = 2000 # 2000 * 5m = 10,000 min; /60 = 166 hrs 40 min (~7 days); so add 10k min to each loop
                              # which is 10k min * 60 sec * 1000 milli = 
        params = {}
        print(f"\n"  
              f"    now        :{dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}\n"
              f"    fetch start:{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}\n"
              f"    fetch end  :{dt.fromtimestamp(ep_endDate  / 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}")
        list_5minKlines = exchange.fetchOHLCV(symbol, timeframe, since, numberOfKlines, params)
        # above line is printing this:
        # {'resolution': '300', 'from': 1671400500, 'to': 1671668960, 'symbol': 'OPUSD'}  
        # and I can't find where the fuck it's coming from!!!-->it was in phemex.py)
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
        # psycopg2.extras.execute_values(cur, sql, argslist, template=None, page_size=100, fetch=False)        
        # execute_values(cur, sql, argslist) #least required (I added addtionalColumnValue)
        execute_values(cur, sql, argslist, template, 5, False, coin)
        connection.commit()
        # 2000 * 5m = 10,000 min; /60 = 166 hrs 40 min (~7 days); so add 10k min to each loop
        # which is 10k min * 60 sec * 1000 milli = 
        # dateadd (+10,000 min (2,000 lines @ 5 min))```````````````````````````
        # 10,000 min = 600 million milliseconds (10,000 min * 60 sec * 1000 ms); that's what we're adding
        linesToAdd = numberOfKlines * 5 * 60 * 1000
        ep_startDate = ep_startDate + linesToAdd
        print(f"    waiting 7s, then next try will be (if ep_startDate < ep_endDate):\n"
              f"    ep_startDate::{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}\n"
              f"    ep_endDate::::{dt.fromtimestamp(ep_endDate  / 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}")
        sleep(7)
    counter += 1


print(
    f"done: {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}=========================================="
    )