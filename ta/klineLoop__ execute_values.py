'''from  execute_values.py and klineInsertLoop.py
implement execute_values in klineInsertLoop
functionalize
'''
import config_ta
from datetime import datetime as dt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import *
from time import sleep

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
str_startDate0 = '21.09.01 00:00:00.000'
# str_endDate    = 'whatever it is now'
# dt_endDate     = dt.strptime(str_endDate, "%m/%d/%y")
ep_startDate0  = int(dt.strptime(str_startDate0,'%y.%m.%d %H:%M:%S.%f').timestamp() * 1000)       
ep_endDate     = int(dt.now().timestamp() * 1000)

coins = ['btc', 'fil', 'woo']

# loop through each coin, reseting start date for each new coin=========================================================
for coin in coins:

    # reseting for each new coin
    ep_startDate = ep_startDate0
    # # from string parse time
    # dt_startDate = dt.strptime(str_startDate, "%m/%d/%y %H:%M:%S")
    thisSymbol = fn_phemexSymbolFromTVsymbol(coin)
    print(
        f"next coin/symbol {coin}/{thisSymbol}, {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}=========================================="
        )


    # fetch, then insert, a batch for every 2000-line batch (10k-mins-worth)============================================
    while ep_startDate < ep_endDate:
        # (fetch) kline variables```````````````````````````````````````````````
        symbol    = thisSymbol
        timeframe = '5m'
        since     = ep_startDate 
        numberOfKlines = 4 # 2000 * 5m = 10,000 min; /60 = 166 hrs 40 min (~7 days); so add 10k min to each loop
                              # which is 10k min * 60 sec * 1000 milli = 
        params = {}
        print('vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')
        print(f"fetch start :         <{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}> {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}")
        list_5minKlines = exchange.fetchOHLCV(symbol, timeframe, since, numberOfKlines, params)
        print(f'    symbol::{symbol} len ::{len(list_5minKlines)}')
        # print(list_5minKlines)
        # quit()

        # (insert) execute_values postgres variables ```````````````````````````
        sql_insertListOfLists = '''
                INSERT INTO tb_link(
                    in_spacetime, dp_open, dp_high, dp_low, dp_close, in_volume
                )VALUES
                    %s
                '''
        cur      = cursor
        sql      = sql_insertListOfLists
        argslist = list_5minKlines
        template = "[[%s, %s, %s, %s, %s, %s]]"

        print(f"execute_values start: <{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}> {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}")
        execute_values(cur, sql, argslist, template=None, page_size=100, fetch=False)
        # execute_values(cur, sql, argslist, template)
        connection.commit()
        print(f"execute_values end  : <{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}> {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}")

        # dateadd (+10,000 min (2,000 lines @ 5 min))
        # dt_startDate = dt_startDate + datetime.timedelta(minutes=15)
        # 10,000 min = 600 million milliseconds (10,000 min * 60 sec * 1000 ms)
        lines2000 = 10000 * 60 * 1000
        ep_startDate = ep_startDate + lines2000
        print(f"______waiting 2 sec...<{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}> {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}")
        sleep(2)
        print(f"_done waiting 2 sec...<{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}> {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}")
        
        print('^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^')
        quit()


"""
need:
fn get symbol from coin  
    fn_phemexSymbolFromTVsymbol()
fn get epoch milli from dateTimeSeconds """