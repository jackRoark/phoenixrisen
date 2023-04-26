# from ta\ohlcv\klineLoop__execute_values.py
from datetime import datetime as dt, timezone
from time import sleep
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_eins')#for fns_misc, fn_liveSymbols(
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')#for config_ta, psycopg2 connection
from fns_misc import *
import config_ta

#region: ccxt constants---------------------------------------------------------
import ccxt
exchange = ccxt.kucoinfutures({
    # 'apiKey': config.API_KEY__PHEMEX,
    # 'secret': config.SECRET_KEY__PHEMEX,
    # 'options': {
    #     'defaultType': 'swap',
    #     'enableRateLimit': True, #default
    #     # 'verbose': True
    # }
})
#endregion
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
str_startDate0 = '2023-03-14 00:00:00+00:00'                             #||||||                                     
# see ta\ohlcv\epochUTC.py                                   
epochSeconds10digit_startDate = int(dt.strptime(str_startDate0,'%Y-%m-%d %H:%M:00+00:00').replace(tzinfo=timezone.utc).timestamp())
# end date ---------------------------------------------------------------------
# manually...(comment out second epochSeconds10digit_endDate)
# end date is only being used for my while statement. the end date to pass to ccxt/kucoin is calculated later, below
str_endDate0 = '2023-04-20 00:15:00+00:00'
# see ta\ohlcv\epochUTC.py                                   
epochSeconds10digit_endDate = int(dt.strptime(str_endDate0,'%Y-%m-%d %H:%M:00+00:00').replace(tzinfo=timezone.utc).timestamp())   
print("epochSeconds10digit_endDate:::", epochSeconds10digit_endDate)
# ...or now(), converted to utc...(uncomment second epoch_endDate below)
# epochSeconds10digit_endDate = int(dt.now(timezone.utc).timestamp())   #||||||| 
# print("epochSeconds10digit_endDate222:::", epochSeconds10digit_endDate)
# quit()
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
    # print(len(list_liveSymbols_0))
    # print(len(list_skipThese))
    # print(len(list_onlyThese))
    # print(len(list_liveSymbols))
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
    # print(len(list_liveSymbols_0))
    # print(len(list_selectSymbols))
    # print(len(list_liveSymbols))
    list_discrep = [coin for coin in list_selectSymbols if coin not in list_liveSymbols]
    # print(list_discrep)
    # print('btc is being excluded because of the "u" but that''s ok ')
    # print('updating ALL coins in date range (not just most volatile and volume) and in live')
    # print('dates: auto start and auto end')
    # quit()
else:
    print('error')
    # quit()

exec(open('ta\ohlcv\list_coins_phemexUSDunionKucoinfuturesUSDT.py').read())
print('list_phemexJOINkucoin:::', list_phemexJOINkucoin)

# job desciption ===============================================================
print("job desciption =================================================")
# back to formatted, keeping utc. see bottom of https://blog.ganssle.io/articles/2019/11/utcnow.html
print("dateStart::", dt.fromtimestamp(epochSeconds10digit_startDate, tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f'), epochSeconds10digit_startDate, flush=True)
print("dateEnd  ::", dt.fromtimestamp(epochSeconds10digit_endDate  , tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f'), epochSeconds10digit_endDate  , flush=True)
# print("coinList", list_liveSymbols, flush=True)
print("job desciption end =============================================")

counter = 1
# loop through each coin, reseting start date for each new coin=========================================================
for symbol in list_phemexJOINkucoin:
    whileLoop_startDateSeconds = epochSeconds10digit_startDate
    whileLoop_endDateSeconds   = epochSeconds10digit_endDate
    coin   = symbol.replace('USD', '').replace('u', '') # it's already coming in clean--no longer needed
    symbol = coin + 'USDTM'
    print(
        f"vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv {counter}/{len(list_liveSymbols)}\n"
        f"next coin/symbol {coin}/{symbol}, now:{dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}"
        )
    # fetch, then insert, a batch for every 2000-line batch (10k-mins-worth)============================================
    counterB = 1
    while whileLoop_startDateSeconds < whileLoop_endDateSeconds:# and counter < 5
        # prepare kline variables```````````````````````````````````````````````
        dateStartMilli = whileLoop_startDateSeconds * 1000
        numberOfKlines = 200 
        dateEndMilli   = dateStartMilli + 5 * 60 * 1000 * (numberOfKlines-1)
        # above is: how many milli to add for this numberOfKlines?:
        # 5 min * 60 sec * 1000 milli * (numberOfKlines - 1 that you start with)
        # ex. for the -1: if start is 1:35 and numberOfKlines is 2, and you don't subtract the 1, then you end up with 
        # 1:45 end, thus: 1:35, 1:40, 1:45
        
        # for kucoin`````````````````````````````````````````````````````````````
        params = {
            'symbol'     : symbol, 
            'granularity': '5', # (kucoin:5min/kucoinfutures:5/ccxt:5m)
            'from'       : dateStartMilli, 
            'to'         : dateEndMilli
        }
        # params = {}
        print('    params:::', params)
        print('dateEndMilli-dateStartMilli:::', dateEndMilli, dateStartMilli, dateEndMilli-dateStartMilli)

        # for ccxt```````````````````````````````````````````````````````````````
        symbol    = symbol
        # timeframe = '3m' # (kucoin:5min/ccxt:5m) was a test # not used anymore
        # limit     = numberOfKlines                          # not used anymore
        # since     = dateStartMilli                          # not used anymore

        print(f"\n"  
              f"    now        :{dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')} -- {coin}-{counter}/{len(list_liveSymbols)} -- {counterB}\n"
              f"    fetch start:{dt.fromtimestamp(whileLoop_startDateSeconds, tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f')}\n"
              f"    fetch end  :{dt.fromtimestamp(whileLoop_endDateSeconds  , tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f')}")
        # fetch_ohlcv(self, symbol: str, timeframe='1m', since: Optional[int] = None, limit: Optional[int] = None, params={})
        # i'm using params so the only required is symbol
        list_5minKlines = exchange.fetchOHLCV(symbol=symbol, params=params)
        print(f"    howManyKlines:{len(list_5minKlines)}")

        # request includes the coin, hence it's not returned, however it's needed for each record in the db, so it's 
        # inserted in the second position below
        for list in list_5minKlines:
            list.insert(1, coin)
        # print(f"  list_5minKlines:{list_5minKlines}")

        # (insert) execute_values postgres variables ```````````````````````````
        sql_insertListOfLists = '''
                INSERT INTO tb_ohlcv_kucoinfutures(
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
        linesToAdd = numberOfKlines * 5 * 60 # numberOfKlines * 5 m * 60 s * xxx1000 ms (how many ms to add to the unix date)
        whileLoop_startDateSeconds = whileLoop_startDateSeconds + linesToAdd
        print(f"    waiting 6s, then next try will be (if whileLoop_startDateSeconds < whileLoop_endDateSeconds):\n"
              f"    whileLoop_startDateSeconds::{dt.fromtimestamp(whileLoop_startDateSeconds, tz=timezone.utc)} utc:{whileLoop_startDateSeconds}\n"
              f"    whileLoop_endDateSeconds::::{dt.fromtimestamp(whileLoop_endDateSeconds  , tz=timezone.utc)} utc:{whileLoop_endDateSeconds  }"
              )
        sleep(6)
        counterB += 1
    counter += 1


print(
    f"done: {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}=========================================="
    )
    