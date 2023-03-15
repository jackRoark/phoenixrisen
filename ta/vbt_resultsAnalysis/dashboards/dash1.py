import psycopg2
import pandas as pd
import streamlit as st
import numpy as np
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
import config_ta

import psycopg2
import psycopg2.extras #for dict cursor
from sqlalchemy import create_engine, text
# sql dataframe ------------------------------------------------------------------
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine = create_engine(connection_SQLAlchemy)

# st.title("title from aug 2022")
# st.subheader("subheader:: from aug 2022")
# st.write("regular lorem ipsum")
# st.markdown('<a href="#">some link</a>')
# """
# <a href="#">some link</a>
# """
# st.sidebar.markdown("[Section 1](#section-1)")
# df_exampleRandom = pd.DataFrame(np.random.randn(50,20), columns=('col %d' % i for i in range(20)))
df_exampleRandom = pd.DataFrame(np.random.randn(50,3), columns=('pnl', 'pnl_cum', 'winrate'))
# st.dataframe(df_exampleRandom)
# st.image("https://www.tradingview.com/x/oCKPZarp/")

option = st.sidebar.selectbox('piock date range', ('8/11-1/11', '11/9-3/1'))

# if option == '8/11-1/11':
#     st.write('8/11-1/11 chart goes here')
#     st.line_chart(df_exampleRandom)
# if option == '11/9-3/1':
#     st.write('11/9-3/1 chart goes here')
#     st.bar_chart({"data": [1, 5, 2, 6, 2, 1]})
#     st.line_chart({"data": [5, 2, 6, 2, 1, 7]})
# -----------------------------------------------------------------------------=
def fn_showChart(chartNumber, chartStyle):
    st.header(option)
    st.write(f'will show a {chartStyle} chart # {chartNumber}')

button1Response = st.sidebar.button('label1',                  on_click=fn_showChart, args=(2, 'advanced'), type="secondary", use_container_width=True)
button2Response = st.sidebar.button('label2',                  on_click=fn_showChart, args=(1, 'basic')   , type="primary"  , use_container_width=True)
button3Response = st.sidebar.button('1\n\nNot an ordered list.', on_click=fn_showChart, args=(3, 'cosmic'), type="secondary", use_container_width=True)
st.write(f'button 1 Response: {button1Response}')
st.write(f'button 2 Response: {button2Response}')
st.write(f'button 3 Response: {button3Response}')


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
        --,TRUNC("Max Drawdown [%]"::DECIMAL, 2) as "ddMax"
        ,to_char("Max Drawdown [%]", '999D99')"ddMax"
        , substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration"))::int "ddDays"
        ,"Start" start
        ,substring("End" from 0 for position(' ' in "End")) end
    FROM "tb_aps_220811_230102_inSample"
    WHERE 1=1
        AND "sn_atrMultiplierTP" >= "sn_atrMultiplierSL"  
        AND "Win Rate [%]" >= """ + winrate +  """
        AND "Total Trades" >= """ + tt +  """ 
    """       

df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
st.sidebar.dataframe(df_queryResults, use_container_width=True,height=500)
# sql dataframe end---------------------------------------------------------------
thisSesion = st.session_state
# st.write(thisSesion)
if 'session_stat' not in thisSesion:
    thisSesion['session_stat'] = 'trio_short_rrr'
    
# st.session_state
thisSesion