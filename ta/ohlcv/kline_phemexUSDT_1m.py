# kline_phemexUSDT_1m.py
# from
# kline_phemexUSDT.py
# Adjusted for 1-minute interval + Python 3.11 + Psycopg 3
from datetime import datetime as dt, timezone
from time import sleep
import sys
import csv
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_old/gcf_aroonHTFs_v2')  # for fns_misc, fn_liveSymbols
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')  # for config_ta
from fns_misc import * # requests is here
import config_ta

#region: Psycopg 3 connection -------------------------------------------------
import psycopg

connection = psycopg.connect(
    user     = config_ta.DB_USER,
    password = config_ta.DB_PASS,
    host     = config_ta.DB_HOST,
    port     = config_ta.DB_PORT,
    dbname   = config_ta.DB_NAME   # note: parameter name is "dbname" in Psycopg 3
)
#endregion

# dates to get ohlcv for ===============================================================================================
# start date -------------------------------------------------------------------
# dynamic*, from sql each time...(comment out second str_startDate0) *just gets most current-2--no checks are done.
f = open("D:/_/gitRepos/phoenixRisen/ta/ohlcv/groupDate.pgsql")
psSql_selectStartDate = f.read()
f.close()
sql_getStartDate0 = psSql_selectStartDate

with connection.cursor() as cursor:
    cursor.execute(sql_getStartDate0)
    dt_startDate0 = cursor.fetchone()[0]
str_startDate0 = str(dt_startDate0)
# ...or manually (uncomment second str_startDate0 below)
str_startDate0 = '2026-08-10 13:36:00+00:00'                             #||||||      

epochSeconds10digit_startDate = int(
    dt.strptime(str_startDate0, '%Y-%m-%d %H:%M:00+00:00')
    .replace(tzinfo=timezone.utc)
    .timestamp()
)

# end date ---------------------------------------------------------------------
epochSeconds10digit_now = int(dt.now(timezone.utc).timestamp())
epochSeconds10digit_endDate = epochSeconds10digit_now

# coins to get ohlcv for ===============================================================================================
# list_phemexUSDT = fn_liveSymbolsUSDT()
# list_phemexUSDT = [
#     # 'BEAMUSDT',
#     # 'KASUSDT',
#     # 'APIUSDT',
#     'TSTUSDT'
# ]
# load symbols + their individual start dates from CSV
# csv_path = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\turnoverVolOI.csv"
csv_path = r"turnoverVolOI.csv"
list_symbols24 = []   # list of (symbol, start_epoch_seconds)

# for date max lookback
now = dt.now(timezone.utc)
six_months_ago = now - timedelta(days=182)          # approximate 6 months
six_months_ago_ts = int(six_months_ago.timestamp())

with open(csv_path, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        symbol_ = row['Symbol'].strip()
        list_time_str = row['ListTime'].strip() # ListTime format: "2025.10.02 12:40"
        start_dt = dt.strptime(list_time_str, '%Y.%m.%d %H:%M').replace(tzinfo=timezone.utc)
        dateStart_ = int(start_dt.timestamp())
        list_symbols24.append((symbol_, dateStart_))
        











print(list_symbols24);quit()
# now we filter list_symbols24
# max date back
# min Turnover,Volume,OpenInterestRv,

# if ListTime > [6 months ago]
#     ListTime = now() - [6 months] # replace w/new date
# if Turnover < 500_000
#     [delete from list]
# if OpenInterestRv < 500_000
#     [delete from list]

# job description ===============================================================
# print("job description =================================================")
# print("dateStart::", dt.fromtimestamp(epochSeconds10digit_startDate, tz=timezone.utc)
#       .strftime('%Y.%m.%d %H:%M:%S.%f'), epochSeconds10digit_startDate, flush=True)
# print("dateEnd  ::", dt.fromtimestamp(epochSeconds10digit_endDate, tz=timezone.utc)
#       .strftime('%Y.%m.%d %H:%M:%S.%f'), epochSeconds10digit_endDate, flush=True)
# print("coinList", "tba", flush=True)
# print("job description end =============================================")

counter = 1
for symbol, dateStart in list_symbols24:
    whileLoop_startDateSeconds = dateStart
    whileLoop_endDateSeconds = epochSeconds10digit_endDate

    print(
        f"vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv "
        f"{counter}/{len(list_symbols24)}\n"
        f"next coin/symbol {symbol}, start={dt.fromtimestamp(dateStart, tz=timezone.utc)}, "
        f"now:{dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}"
    )

    counterB = 1
    while whileLoop_startDateSeconds < whileLoop_endDateSeconds:
        # ----- 1-minute batch settings -----
        dateStartSeconds = whileLoop_startDateSeconds
        numberOfKlines = 20          # 20 × 1 min = 20 minutes per request
        dateEndSeconds = dateStartSeconds + 60 * numberOfKlines

        if dateEndSeconds > epochSeconds10digit_now:
            dateEndSeconds = epochSeconds10digit_now

        endpoint = 'https://api.phemex.com/exchange/public/md/v2/kline/list?symbol='
        fromEpochSec = str(dateStartSeconds)
        toEpochSec = str(dateEndSeconds)
        resolution = '60'            # 1-minute resolution
        url = (endpoint + symbol +
               '&from=' + fromEpochSec +
               '&to=' + toEpochSec +
               '&resolution=' + resolution)

        print(
            f"\n"
            f"    now        :{dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')} -- {symbol}  {counterB}\n"
            f"    fetch start:{dt.fromtimestamp(whileLoop_startDateSeconds, tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f')}\n"
            f"    fetch end  :{dt.fromtimestamp(whileLoop_endDateSeconds,   tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f')}\n"
            f"    batch start:{dt.fromtimestamp(dateStartSeconds,           tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f')} {dateStartSeconds})\n"
            f"    batch end  :{dt.fromtimestamp(dateEndSeconds,             tz=timezone.utc).strftime('%Y.%m.%d %H:%M:%S.%f')} ({dateEndSeconds} = {dateEndSeconds - dateStartSeconds}s)\n"
            f"    url        :{url}"
        )

        try:
            response = requests.get(url).json()
            list_1minKlines = response['data']['rows']
            print(f"    howManyKlines:{len(list_1minKlines)} returned in response")
            # print("list_1minKlines:::", list_1minKlines)

            # ----- Psycopg 3 multi-row insert -----
            sql_insert = """
                INSERT INTO tb_ohlcv_phemex_usdt_1m (
                    in_spacetime, dp_lastclose, dp_open,
                    dp_high, dp_low, dp_close,
                    dp_volume, dp_turnover, vc_symbol
                ) VALUES (
                    %s, %s, %s,
                    %s, %s, %s, 
                    %s, %s, %s
                )
                ON CONFLICT DO NOTHING
            """
            # Prepare rows: each original row + the symbol
            rows_to_insert = [ [row[0]] + row[2:] for row in list_1minKlines ]
            with connection.cursor() as cur:
                # print("Number of placeholders in SQL:", sql_insert.count("%s"))
                # print("Length of first row:", len(rows_to_insert[0]) if rows_to_insert else "no rows")
                # print("First row sample:", rows_to_insert[0] if rows_to_insert else None)
                # print("Raw first kline from API:", list_1minKlines[0])
                # print("Length of raw kline:", len(list_1minKlines[0]))
                cur.executemany(sql_insert, rows_to_insert)
            connection.commit()

        except Exception as e:
            thisErrorMessage = str(e)
            print(
                f'    **********************************************************************************************************************\n'
                f'    *** {thisErrorMessage} ***********************************************************************************************\n'
                f'    **********************************************************************************************************************'
            )

        # Advance the window
        secondsToAdd = numberOfKlines * 60          # 1-minute bars
        whileLoop_startDateSeconds = whileLoop_startDateSeconds + secondsToAdd + 60

        print(
            f"    waiting 1s, then next try will be "
            f"(if whileLoop_startDateSeconds < whileLoop_endDateSeconds):\n"
            f"    whileLoop_startDateSeconds::{dt.fromtimestamp(whileLoop_startDateSeconds, tz=timezone.utc)} "
            f"utc:{whileLoop_startDateSeconds}\n"
            f"    whileLoop_endDateSeconds::::{dt.fromtimestamp(whileLoop_endDateSeconds, tz=timezone.utc)} "
            f"utc:{whileLoop_endDateSeconds}"
        )
        sleep(1)
        counterB += 1
    counter += 1

print(f"done: {dt.now().strftime('%Y.%m.%d %H:%M:%S.%f')}==========================================")
connection.close()