import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
import config_ta
import pandas as pd
import psycopg2
import psycopg2.extras #for dict cursor

connection = psycopg2.connect(
    user     = config_ta.DB_USER,
    password = config_ta.DB_PASS,
    host     = config_ta.DB_HOST,
    port     = config_ta.DB_PORT,
    database = config_ta.DB_NAME
)
cursor = connection.cursor(cursor_factory=psycopg2.extras.DictCursor)

# cursor.execute("""
#     INSERT INTO tb_kleintest(
#         ut_spacetime, tx_symbol, dp_open, dp_high
#     )VALUES(
#         %s, %s, %s, %s
#     )
#     """, (kline[0]/1000, symbol, kline[1], kline[2]) )

winrate = "50"
tt = "50"
cursor.execute("""
    SELECT 
        "sn_stratToUse",
        ROUND("sn_atrMultiplierTP"::DECIMAL, 2) TP,
        ROUND("sn_atrMultiplierSL") SL,
        "vc_coin" 
        ,ROUND("Win Rate [%]"::DECIMAL, 1) as winrate
        ,"Total Trades" tt-- totalTrades
        ,ROUND("Total Return [%]"::DECIMAL, 2) as return
        , TRUNC("Profit Factor"::DECIMAL, 2) as "PF" --"Profit Factor"
        ,TRUNC("Max Drawdown [%]"::DECIMAL, 2) as "ddMax"
        , substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration"))::int "ddDays"
        ,"Start" start
        ,substring("End" from 0 for position(' ' in "End")) end
    FROM "tb_aps_220811_230102_inSample"
    WHERE 1=1
        AND "sn_atrMultiplierTP" >= "sn_atrMultiplierSL"  
        AND "Win Rate [%]" >= """ + 
        winrate 
        +  """
        AND "Total Trades" >= """ + 
        tt 
        +  """
    ORDER BY
        return DESC
    """
)
# print(cursor.fetchall())
dict_results = cursor.fetchall()
for results in dict_results:
    print('sn_stratToUse')
    print(results[1])
    print(results[2])
    print('----')

# connection.commit()
