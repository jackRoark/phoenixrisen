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


# initialize all session states=================================================
# st.write("sessionState before::", st.session_state)
if 'ss_selected_tb_aps' not in st.session_state:
    st.session_state.ss_selected_tb_aps = 'see below'
    st.session_state.ss_buttoned_tb_ta  = 'none'
    st.session_state.ss_column          = 'none'
st.write("sessionState after initialize::", st.session_state)
# db calls =====================================================================



#region: COLUMNS ===============================================================
# COLUMNS ======================================================================
col1, col2 = st.columns(2)
col1.write('col1----------------------------------------------------------')
col2.write('col2----------------------------------------------------------')
def showCharts(strat, tp, sl, coin):
    # common to BOTH columns =======================================================
    this_sn_stratToUse = strat
    this_tp            = tp
    this_sl            = sl
    this_vc_coin       = coin
    thisTickangle      = -40

    # build this: '(''trio_short_rrr'', 2, 7, ''EOS'')'   
    # no, build THIS: ('trio_short_rrr', 7, 5, 'AUDIO')
    thisColumn = "'(''" + this_sn_stratToUse + "'', " + str(this_tp)  + ", " + str(this_sl) + ", ''" + this_vc_coin + "'')'" 
    title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + " , *" + this_vc_coin 
    st.write('built thisColumn:::', thisColumn)
    st.session_state['ss_column'] = thisColumn
    st.write("sessionState after built colunm::", st.session_state)
    thisColumn
    # thisColumn = "'(''trio_short_rrr'', 5, 5, ''CRV'')'"
    thisColumn
    like2 = str(this_tp).strip()  + ", " + str(this_sl)
    like2 = '7,' + " " + '6'
    thisColumnFinally = "'(''trio_short_rrr'', 2, 7, ''EOS'')'"
    thisColumnFinally = "'(''quad_short_rrrr'', 8, 6, ''KAVA'')'"
    thisColumnFinally = "'(''quad_short_rrrr'', 3, 3, ''100JASMY'')'"
    st.write('thisColumnFinally thisColumnFinally:::', thisColumnFinally)
    st.write('thisColumn thisColumn:::', thisColumn)
    thisColumnStripped = "'" + this_sn_stratToUse + str(this_tp).strip() + str(this_sl).strip() + this_vc_coin + "'"
    st.write('thisColumnStripped thisColumnStripped:::', thisColumnStripped)


    # thisColumnFinally = ""
    # COLUMN 1 =================================================================
    with col1:
        sql = """
            SELECT 
                LEFT("Entry Timestamp", 10)         inDate
                ,ROUND("PnL"::DECIMAL, 2)            pnl
                ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
                ,"Column"
                , translate("Column", '() ,''',  '')
            FROM 
                "tb_ta_220811_230102_inSample"
            WHERE   
                1=1
               AND translate("Column", '() ,''',  '') = """ + thisColumnStripped + """
            ORDER BY 
                inDate 
            LIMIT 20
            """
        sql
        df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
        df_queryResults
#endregion
#region: LEFTNAV ===============================================================
# LEFTNAV ======================================================================
# SELECT BOX table used to get list of strats
SELECT_tb_aps = st.sidebar.selectbox(label='Select table used to get list of strats:', options= ('see below', 'tb_aps_220811_230102_inSample', 'tb_aps_220916_230207_inSample', 'tb_aps_221109_230111'))
st.sidebar.write('You selected:', SELECT_tb_aps)
# AFTER tb_aps DB for list of strats has been SELECTED, show list
if SELECT_tb_aps != 'see below':
#region: BUTTONS
    st.session_state.ss_SELECT_tb_aps = SELECT_tb_aps
    st.sidebar.write("sessionState AFTER SELECTION::", st.session_state)

    bool_tp_GTE_sl=True 
    this_winrate=67.0 
    this_tt=19 
    this_return=20.00 
    str_stratType='both' 
    this_orderBy='tt'

    if bool_tp_GTE_sl:
        this_tp_GTE_sl = '"sn_atrMultiplierTP" >= "sn_atrMultiplierSL"'
    else:
        this_tp_GTE_sl = '2 = 2'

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
            ,ROUND("Total Return [%]"::DECIMAL, 2)        as return
            , TRUNC("Profit Factor"::DECIMAL, 2)          as pf
            ,TRUNC("Max Drawdown [%]"::DECIMAL, 2)        as ddmax
            , substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration"))::int as dddays
            ,"Start"                                                                                      as start
            ,substring("End" from 0 for position(' ' in "End"))                                           as end
        FROM "tb_aps_220811_230102_inSample"
        WHERE 1=1
            AND                       """ +     this_tp_GTE_sl +  """
            AND "Win Rate [%]"     >= """ + str(this_winrate)  +  """
            AND "Total Trades"     >= """ + str(this_tt     )  +  """ 
            AND "Total Return [%]" >= """ + str(this_return )  +  """
            AND                       """ +     this_stratType +  """ 
        ORDER BY
            """ + this_orderBy +  """
            DESC 
        LIMIT 20
        """
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
    # list_fromSeries_inDate  = df_queryResults.indate #I guess you don't need list, then
    # print(df_queryResults)
    # print(sql)

    for i in range(0, len(df_queryResults)):
        # print(df_queryResults.iloc[i]['indate'], df_queryResults.iloc[i][], df_queryResults.iloc[i].pnl_cum)
        this_strat   = df_queryResults.iloc[i][0]
        this_tp      = df_queryResults.iloc[i][1]
        this_sl      = df_queryResults.iloc[i][2]
        this_coin    = df_queryResults.iloc[i][3]
        this_winrate = df_queryResults.iloc[i][4]
        this_tt      = df_queryResults.iloc[i][5]
        this_return  = df_queryResults.iloc[i][6]
        this_pf      = df_queryResults.iloc[i][7]
        this_ddmax   = df_queryResults.iloc[i][8]
        this_dddays  = df_queryResults.iloc[i][9]

        buttonName = (this_strat + '_' + this_tp.strip() + '_' + this_sl.strip() + '_' + this_coin + ' (' + str(this_winrate) + '% $' + str(this_return) + ')')
        button_stratClicked = st.sidebar.button(label=buttonName, on_click=showCharts, args=(this_strat, this_tp, this_sl, this_coin))
#endregion

        if button_stratClicked:
            buttonName
            button_stratClicked
#endregion












# # tb_ta tables to compare in columns
# st.sidebar.write("select 2 tb_ta tables to compare:")
# st.sidebar.subheader('later: -----------------------')
# st.sidebar.write("select 2 tb_ta tables to compare:")
# check__tb_ta_left = st.sidebar.checkbox(label="Leftt col chart", key='tb_ta_left')
# check__tb_ta_rght = st.sidebar.checkbox(label="Right col chart", key='tb_ta_rght')
# st.sidebar.write(check__tb_ta_left, check__tb_ta_rght)
       