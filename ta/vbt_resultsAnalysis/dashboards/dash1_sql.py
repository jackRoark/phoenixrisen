# see SO 75310173 for issues with SQLAlchemy and dataframes and 
# https://docs.sqlalchemy.org/en/20/core/engines.html  and (had to use "text()")
# I commented out the psycopg2 way and made the SQLAlchemy work, because pandas
# was saying "
#     UserWarning: pandas only supports SQLAlchemy connectable (engine/connection) 
#     or database string URI or sqlite3 DBAPI2 connection. Other DBAPI2 objects 
#     are not tested. Please consider using SQLAlchemy.
#         df_queryResults = pd.read_sql_query(sql=sql, con=connection)
# "
# but we'll see what happens when we use latest verison of panada, psycopg, 
# SQLAlchemy and flask in the new venv_pgsqlFlask

import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
import config_ta
import pandas as pd
import psycopg2
import psycopg2.extras #for dict cursor
from sqlalchemy import create_engine, text

# connection = psycopg2.connect(
#     user     = config_ta.DB_USER,
#     password = config_ta.DB_PASS,
#     host     = config_ta.DB_HOST,
#     port     = config_ta.DB_PORT,
#     database = config_ta.DB_NAME
# )
# cursor = connection.cursor()
# cursor = connection.cursor(cursor_factory=psycopg2.extras.DictCursor)

connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine = create_engine(connection_SQLAlchemy)


winrate = "50"
tt = "50"

sql = """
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
        AND "Win Rate [%]" >= """ + winrate +  """
        AND "Total Trades" >= """ + tt +  """ 
    """
        

# cursor.execute(sql)
# list_results = cursor.fetchall()
# print('type(list_results)', type(list_results))
# print('list_results', list_results)

df_queryResults = pd.read_sql(sql=text(sql), con=engine.connect())
print('len(df_queryResults)', len(df_queryResults))
# print(df_queryResults[''"sn_stratToUse"''])
# print(df_queryResults[''"sn_stratToUse"''])
print(df_queryResults)
quit()

for results in list_results:
    # print(results.get('sn_stratToUse'))
    print(results[1])
    print(results[2]) 
    print('----')

# results = db.collection("signals").order_by("thisTimeBarClose", direction=firestore.Query.DESCENDING).limit(5).stream()
for result in df_queryResults:
    # price_tp_L = result.get("bandUpper")
    # print(result.get('sn_stratToUse'))
    print("result:::", result)


for i in range(0, len(df_queryResults)):
    print(df_queryResults.iloc[i]['sn_stratToUse'], df_queryResults.iloc[i]['tp'], int(df_queryResults.iloc[i]['sl']))