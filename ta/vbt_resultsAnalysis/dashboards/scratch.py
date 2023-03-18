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
#endregion
#region: sidebar fixes css
st.markdown(f'<style>' +
            f'P{{font-size: 13px}}                                                  ' +
            f'div[data-testid="stVerticalBlock"]{{   gap:0px;      }}        ' +
            f'</style>'
, unsafe_allow_html=True) 
# endregion

# """
# Order of execution: When updating Session state in response to events, 
# a callback function gets executed first, and then the app is executed from top to bottom.
# ...so don't display things INSIDE OF FUNCTIONS!
# """
# st.write("sessionState top of page::", st.session_state)

#region: initialize session defaults for strat list query (tb_aps) =============
# don't do this for widgets, as it's done automatically
# if 'ss_bool_tp_GTE_sl' not in st.session_state: st.session_state.ss_bool_tp_GTE_sl = True
# if 'ss_this_winrate  ' not in st.session_state: st.session_state.ss_this_winrate   = 67.0
# if 'ss_this_return   ' not in st.session_state: st.session_state.ss_this_return    = 20.00
# if 'ss_this_tt       ' not in st.session_state: st.session_state.ss_this_tt        = 19
# if 'ss_str_stratType ' not in st.session_state: st.session_state.ss_str_stratType  = 'both'
if 'disabled'           not in st.session_state: st.session_state.disabled           = True
if 'ss_tb_aps_rght'     not in st.session_state: st.session_state.ss_tb_aps_rght     = 'tb_aps_test'
if 'ss_list_tt_options' not in st.session_state: st.session_state.ss_list_tt_options = [1, 2, 3, 4, 5]

if 'ss_this_orderBy  '  not in st.session_state: st.session_state.ss_this_orderBy    = 'tt'
if 'ss_showGraph'       not in st.session_state: st.session_state.ss_showGraph       = False
if 'ss_left_title'      not in st.session_state: st.session_state.ss_left_title      = 'nothingYet'
if 'ss_rght_title'      not in st.session_state: st.session_state.ss_rght_title      = 'nothingYet'
if 'ss_df_left   '      not in st.session_state: st.session_state.ss_df_left         = 'nothingYet'
if 'ss_df_rght   '      not in st.session_state: st.session_state.ss_df_rght         = 'nothingYet'
#endregion

# DB CALLS and other functions =================================================
# list of tables to select strats from (on page load)
def db_tb_aps_ALL():
    sql = """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema='public'
        AND table_name LIKE '%tb_aps%'
        ORDER BY table_name"""
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
    return df_queryResults

# list of strats to make buttons (coming from select left)
def db_tb_aps():

    str_stratType  = 'quad'
    this_orderBy   = st.session_state.ss_this_orderBy  

    # wrap table name
    thisTable_quotes = '"' + st.session_state.ss_tb_aps_left + '"'
    if bool_tp_GTE_sl:
        this_tp_GTE_sl = '"sn_atrMultiplierTP" >= "sn_atrMultiplierSL"'
    else:
        this_tp_GTE_sl = '2 = 2' #dummy

    if str_stratType == 'both':
        this_stratType = '3 = 3'
    else:
        this_stratType = 'Left("sn_stratToUse", 5) = \'' + str_stratType + "_'"


    
    # avg/max/etc for tt sliders later
    sql_tt = """
        SELECT 
            mode()      WITHIN GROUP (ORDER BY "Total Trades")                  as mode,
            ROUND(      AVG("Total Trades"                      )::DECIMAL, 0)  as avg,
            ROUND(     (( mode()      WITHIN GROUP (ORDER BY "Total Trades")+MAX("Total Trades"))/2)::DECIMAL, 0) as "avgmodmax",
            ROUND(     (AVG("Total Trades")+MAX("Total Trades"))/2::DECIMAL, 0) as "avgavgmax",
            ROUND(      MAX("Total Trades"                       )::DECIMAL, 0) as max
        FROM 
            """ + thisTable_quotes + """
        WHERE
            """ + this_stratType 
    df_queryResults_tt = pd.read_sql_query(sql=text(sql_tt), con=engine.connect())
    st.session_state.ss_list_tt_options = df_queryResults_tt.values.tolist()
    
    engine.dispose()

    return df_queryResults

st.write("sessionState bottom of page::", st.session_state)
db_tb_aps()
st.write("after::", st.session_state)
