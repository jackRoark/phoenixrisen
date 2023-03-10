import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
import config_ta
import pandas as pd
import psycopg2, psycopg2.extras
from sqlalchemy import create_engine, text
import plotly.graph_objects as go

# psycopg2 for regular query fetchall ------------------------------------------
connection_psycopg2 = psycopg2.connect(
    user     = config_ta.DB_USER,
    password = config_ta.DB_PASS,
    host     = config_ta.DB_HOST,
    port     = config_ta.DB_PORT,
    database = config_ta.DB_NAME
)
cursor1 = connection_psycopg2.cursor()
# cursor2 = connection_psycopg2.cursor(cursor_factory=psycopg2.extras.DictCursor)
cursor2 = connection_psycopg2.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
# sqlalchemy for dataframe -----------------------------------------------------
# (note I'm not importing above, nor using 'text' function (with 'from 
# sqlalchemy import create_engine, text') for sql string)
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine = create_engine(connection_SQLAlchemy)

# build this: '(''trio_short_rrr'', 2, 7, ''EOS'')'   
this_sn_stratToUse = 'trio_short_rrr'
this_tp            = 2
this_sl            = 7
this_vc_coin       = 'EOS'
thisColumn = "'(''" + this_sn_stratToUse + "'', " + str(this_tp)  + ", " + str(this_sl) + ", ''" + this_vc_coin + "'')'" 
sql = """
    SELECT 
        LEFT("Entry Timestamp", 10)         inDate
        ,ROUND("PnL"::DECIMAL, 2)            pnl
        ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
    FROM 
        "tb_ta_220811_230102_inSample"
    WHERE   
        "Column" = """ + thisColumn + """
    ORDER BY 
        inDate 
    """

#region: psycopg
# first psycopg2/fetchall-------------------------------------------------------
# cursor1.execute(sql)
# cursor1_results = cursor1.fetchall()
# # print(cursor1_results)
# # print('^^^ psycopg2/cursor1_results ^^^^^^^^^^^^ ')
# # cursor2.execute(sql)
# # cursor2_results = cursor2.fetchall()
# # print(cursor2_results)
# # print('^^^ psycopg2/cursor2_results ^^^^^^^^^^^^ ')
# # # quit()
# # for results in cursor1_results:
# #     # print(results.get('sn_stratToUse'))
# #     print(results[0], results[1], results[2]) 
# # print('^^^ psycopg2/fetchall ^^^^^^^^^^^^ ')
# print(list(cursor1_results))
# quit()

#endregion

# then sqlalchemy/dataframe-----------------------------------------------------
df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
# print(df_queryResults)
# print('^^^ df_queryResults ^^^')

# for i in range(0, len(df_queryResults)):
#     print(df_queryResults.iloc[i][0], df_queryResults.iloc[i]['pnl'], df_queryResults.iloc[i][2])
# print('^^^ sqlalchemy/dataframe ^^^^^^^^^^^^ ')


# fig = go.Figure()
# fig.add_trace(
#     go.Bar()
    
    
#     )

print(df_queryResults.pnl)
print(type(df_queryResults.pnl))
list_fromSeries_inDate  = df_queryResults.indate.tolist() 
list_fromSeries_pnl     = df_queryResults.pnl.tolist() 
list_fromSeries_pnl_Cum = df_queryResults.pnl_cum.tolist() 
print(list_fromSeries_inDate)
print(list_fromSeries_pnl)
print(list_fromSeries_pnl_Cum)