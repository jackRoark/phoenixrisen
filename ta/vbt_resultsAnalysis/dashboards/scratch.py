# from sql_for_buttons.py and buttons_twoColumns.py
#region: header
import streamlit as st
st.set_page_config(layout="wide")
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
import config_ta
import pandas as pd
from sqlalchemy import create_engine, text
import plotly.graph_objects as go
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine = create_engine(connection_SQLAlchemy)
# list of strats to make buttons (coming from select left)
def db_tb_aps(dfBelow='dontShow'):
    bool_tp_GTE_sl=True 
    this_winrate=67.0 
    this_tt=19 
    this_return=20.00 
    str_stratType='both' 
    this_orderBy='tt'

    thisTable = 'tb_aps_220811_230102_inSample'

    # wrap table name
    thisTable_quotes = '"' + thisTable + '"'
    if bool_tp_GTE_sl == 'tpGTEsl':
        this_tp_GTE_sl = '"sn_atrMultiplierTP" >= "sn_atrMultiplierSL"'
    elif bool_tp_GTE_sl == 'tp_LT_sl':
        this_tp_GTE_sl = '2 = 2' #dummy
    else:
       'error2' 

    if str_stratType == 'both':
        this_stratType = '3 = 3'
    else:
        this_stratType = 'Left("sn_stratToUse", 5) = \'' + str_stratType + "_'"


    sql = """
        SELECT 
            "sn_stratToUse"                               as strat,
            to_char("sn_atrMultiplierTP", '9')            as tp,
            to_char("sn_atrMultiplierSL", '9')            as sl,
            "vc_coin"                                     as coin
            ,ROUND("Win Rate [%]"::DECIMAL, 1)            as winrate
            ,"Total Trades"                               as tt
           -- ,ROUND("Total Return [%]"::DECIMAL, 2)        as return
           -- , TRUNC("Profit Factor"::DECIMAL, 2)          as pf
           -- ,TRUNC("Max Drawdown [%]"::DECIMAL, 2)        as ddmax
           -- , substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration"))::int as dddays
            ,"Start"                                                                                                       as start
            ,substring("End" from 0 for position(' ' in "End"))                                                            as end
            ,substring("End" from 0 for position(' ' in "End"))::date - "Start"::date                                      as days
            ,to_char((substring("End" from 0 for position(' ' in "End"))::date - "Start"::date)::numeric /7, '99D9')       as weeks --::numeric needed for decimals
            ,"Total Trades" / (144::numeric/7)                                                                             as ttweekHard
            ,"Total Trades" / ((substring("End" from 0 for position(' ' in "End"))::date - "Start"::date)::numeric /7)       as ttweek
            FROM 
            """ + thisTable_quotes + """
        WHERE 1=1                                                      --\n
            AND "Win Rate [%]"     >= """ + str(this_winrate)  +  """  --\n
            AND "Total Trades"     >= """ + str(this_tt     )  +  """  --\n
            AND "Total Return [%]" >= """ + str(this_return )  +  """  --\n
            AND                       """ +     this_stratType +  """  --\n
        ORDER BY
            """ + this_orderBy +  """
            DESC --\n
        """    
   
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())

    engine.dispose()
    return df_queryResults

print(db_tb_aps())
# print('ttday\n', db_tb_aps().ttday, "\n-----------------------", '\nttweek', db_tb_aps().ttweek)