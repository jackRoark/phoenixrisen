'''from  execute_values.py and klineInsertLoop.py
implement execute_values in klineInsertLoop
functionalize
run like this (first make sure docker's running):
D:\_\gitRepos\phoenixRisen>py -3.10 D:\_\gitRepos\phoenixRisen\ta\ohlcv\klineLoop__execute_values.py 
see onenote:
'''
from datetime import datetime as dt, timezone
from time import sleep
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_eins')#for fns_misc
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')#for config_ta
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

# dates to get ohlcv for =======================================================
# start date -------------------------------------------------------------------
# dynamic, from sql each time...(comment out second str_startDate0)
f = open("ta/ohlcv/groupDate.pgsql")
psSql_selectStartDate = f.read()
f.close()
sql_getStartDate0 = psSql_selectStartDate
cursor.execute(sql_getStartDate0)
dt_startDate0  = cursor.fetchone()[0]
str_startDate0 = str(dt_startDate0)                                                             
# ...or manually (uncomment second str_startDate0 below)
str_startDate0 = '2023-04-20 00:00:00+00:00'          #||||||                                     
# then convert to timestamp epoch for phemex
# first to dt, then to int (epoch micro), then to int (epoch milli)
epoch_startDate = int(dt.strptime(str_startDate0,'%Y-%m-%d %H:%M:00+00:00').timestamp() * 1000) 
print(epoch_startDate)
quit()
# end date ---------------------------------------------------------------------
# manually...(comment out second epoch_endDate)
str_endDate0 = '2023-04-21 23:55:00+00:00'
# then convert to timestamp epoch for phemex
# first to dt, then to int (epoch micro), then to int (epoch milli)
epoch_endDate = int(dt.strptime(str_endDate0,'%Y-%m-%d %H:%M:00+00:00').timestamp() * 1000)     
# ...or now(), converted to utc...(uncomment second epoch_endDate below)
# epoch_endDate = int(dt.utcnow().timestamp() * 1000)      #|||||||                                       

# coins to get ohlcv for =======================================================
# uncomment one:
coinsToGet = 'fromPhemexLive'
# coinsToGet = 'fromTb_ohlcvSelect'
if coinsToGet == 'fromPhemexLive':
    list_liveSymbols_0 = fn_liveSymbols()
    # prolly add this to the function if it becomes frequent
    # I had to add the u and the USD to coins in these lists:
    list_skipThese = []
    list_onlyThese = [
        'u1000LEVERUSD',
        'u1000SPELLUSD',
        'u100ROSEUSD',
        'ALPHAUSD',
        'FLMUSD',
        'HNTUSD',
        'LDOUSD',
        'OPUSD',
        'STGUSD',
        'YFIIUSD',
        'FOOTBALLUSD'
        ]
    # turn one off:
    list_liveSymbols = [coin for coin in list_liveSymbols_0 if coin not in list_skipThese]
    # list_liveSymbols = [coin for coin in list_liveSymbols_0 if coin     in list_onlyThese]
    print(len(list_liveSymbols_0))
    print(len(list_skipThese))
    print(len(list_onlyThese))
    print(len(list_liveSymbols))
    # quit()
elif coinsToGet == 'fromTb_ohlcvSelect':
    # must be in live *and* in select date range
    list_liveSymbols_0 = fn_liveSymbols()
    list_selectSymbols = []
    f = open("ta/ohlcv/SELECT_coinListForKlineloop.pgsql")
    psSql_selectCoins = f.read()
    f.close()
    sql_coinList = psSql_selectCoins
    #tuples are returned, so turn into list and fix names
    cursor.execute(sql_coinList)
    tuples_coinsList = cursor.fetchall() 
    for tupleCoin in tuples_coinsList:
        prefixed = tupleCoin[0].replace('10', 'u10')#1inch doesn't have a 'u'
        suffixed = prefixed + 'USD'
        list_selectSymbols.append(suffixed)
    list_liveSymbols = [coin for coin in list_liveSymbols_0 if coin in list_selectSymbols]
    print(len(list_liveSymbols_0))
    print(len(list_selectSymbols))
    print(len(list_liveSymbols))
    list_discrep = [coin for coin in list_selectSymbols if coin not in list_liveSymbols]
    print(list_discrep)
    print('btc is being excluded because of the "u" but that''s ok ')
    print('updating ALL coins in date range (not just most volatile and volume) and in live')
    print('dates: auto start and auto end')
    # quit()


else:
    print('error')
    # quit()

# job desciption ===============================================================
print("job desciption =================================================")
print("dateStart::", dt.fromtimestamp(epoch_startDate/1e3).strftime('%Y.%m.%d %H:%M:%S.%f'), flush=True)
print("dateEnd  ::", dt.fromtimestamp(epoch_endDate  /1e3).strftime('%Y.%m.%d %H:%M:%S.%f'), flush=True)
print("coinList", list_liveSymbols, flush=True)
print("job desciption end =============================================")

counter = 1
# loop through each coin, reseting start date for each new coin=========================================================
for symbol in list_liveSymbols:
    ep_startDate = epoch_startDate
    ep_endDate   = epoch_endDate
    coin = symbol.replace('USD', '').replace('u', '')
    print(
        f"vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv {counter}/{len(list_liveSymbols)}\n"
        f"next coin/symbol {coin}/{symbol}, now:{dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}"
        )
    # fetch, then insert, a batch for every 2000-line batch (10k-mins-worth)============================================
    counterB = 1
    while ep_startDate < ep_endDate:# and counter < 5
        # (fetch) kline variables```````````````````````````````````````````````
        # symbol    = thisSymbol
        timeframe = '5m'
        since     = ep_startDate 
        numberOfKlines = 2000 # 2000 * 5m = 10,000 min; /60 = 166 hrs 40 min (~7 days); so add 10k min to each loop
        numberOfKlines = 1000 # 2000 * 5m = 10,000 min; /60 = 166 hrs 40 min (~7 days); so add 10k min to each loop
                              # which is 10k min * 60 sec * 1000 milli = 
        ep_startDate = int(ep_startDate/1000)
        ep_endDate   = int(ep_endDate/1000)          
        params = {'limit': 10, 'from': ep_startDate, 'to':ep_endDate}
        # params = {'price': 'mark'}
        print(f"\n"  
              f"    now          :{dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')} -- {coin}-{counter}/{len(list_liveSymbols)} -- {counterB}\n"
              f"    fetch start  :{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}\n"
              f"    fetch end    :{dt.fromtimestamp(ep_endDate  / 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}")
        list_5minKlines = exchange.fetchOHLCV(symbol, timeframe, since=since, limit=numberOfKlines, params=params)
        print(f"    howManyKlines:{len(list_5minKlines)}")
        # print(f"list_5minKlines:{list_5minKlines}")

        # above line is printing this:
        # {'resolution': '300', 'from': 1671400500, 'to': 1671668960, 'symbol': 'OPUSD'}  
        # and I can't find where the fuck it's coming from!!!-->it was in phemex.py)
        
        # request includes the coin, hence it's not returned, however it's needed for each record in the db, so it's 
        # inserted in the second position below
        for list in list_5minKlines:
            list.insert(1, coin)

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
        page_size = numberOfKlines        # page_size = how many rows to put in VALUES of the INSERT statement-->all of 
                                          # it, no?
        template  = "(%s, %s, %s, %s, %s, %s, %s)"
        # print(f'cur       {cur      }')
        # print(f'sql       {sql      }')
        # print(f'argslist  {argslist }')
        # print(f'page_size {page_size}')
        # print(f'template  {template }')

        execute_values(cur=cur, sql=sql, argslist=argslist, template=template, page_size=page_size, fetch=False)
        connection.commit()

        # 2000 * 5m = 10,000 min; /60 = 166 hrs 40 min (~7 days); so add 10k min to each loop
        # which is 10k min * 60 sec * 1000 milli = 
        # dateadd (+10,000 min (2,000 lines @ 5 min))```````````````````````````
        # 10,000 min = 600 million milliseconds (10,000 min * 60 sec * 1000 ms); that's what we're adding
        linesToAdd = numberOfKlines * 5 * 60 * 1000 # numberOfKlines * 5 m * 60 s * 1000 ms (how many ms to add to the unix date)
        ep_startDate = ep_startDate + linesToAdd
        print(f"    waiting 6s, then next try will be (if ep_startDate < ep_endDate):\n"
              f"    ep_startDate::{dt.fromtimestamp(ep_startDate/ 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}\n"
              f"    ep_endDate::::{dt.fromtimestamp(ep_endDate  / 1e3).strftime('%Y.%m.%d %H:%M:%S.%f')}")
        sleep(6)
        counterB += 1
    counter += 1
    # quit()


print(
    f"done: {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}=========================================="
    )