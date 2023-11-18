# from dash_april15th_noFunction.py
# go into the venv first (venv_dashboards), then run streamlit from "dashboards" folder
# iow:
#     PS D:\_\gitRepos\phoenixRisen>cd ta\vbt_resultsAnalysis\dashboards\
#     PS D:\_\gitRepos\phoenixRisen\ta\vbt_resultsAnalysis\dashboards> venv_dashboards\Scripts\activate
#     (venv_dashboards) PS D:\_\gitRepos\phoenixRisen\ta\vbt_resultsAnalysis\dashboards> streamlit run dash_april15th_noFunctionUSDT.py --server.port 8501 --logger.level debug|error
#     or (without cd-ing first)
#     PS D:\_\gitRepos\phoenixRisen> ta\vbt_resultsAnalysis\dashboards\venv_dashboards\Scripts\activate
#     (venv_dashboards) PS D:\_\gitRepos\phoenixRisen> streamlit run ta\vbt_resultsAnalysis\dashboards\dash_april15th_noFunctionUSDT.py --server.port 8501
#region: header
import streamlit as st
st.set_page_config(layout="wide")
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
import config_ta
import pandas as pd
pd.options.display.float_format = '{:,.2f}'.format #doesn't work
pd.options.display.max_rows = 9 #doesn't work
from sqlalchemy import create_engine, text
from sqlalchemy.orm import close_all_sessions
import plotly.graph_objects as go
# from plotly.graph_objs import Line #for deprecation bug but no longer needed? SO 59956479
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine = create_engine(connection_SQLAlchemy)
#endregion
#region: sidebar fixes css
st.markdown(f'<style>' +
            f'P{{font-size: 13px}}                                       ' +
            f'div[data-testid="stVerticalBlock"]{{   gap:0px;      }}    ' +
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
# if 'ss_str_stratType ' not in st.session_state: st.session_state.ss_str_stratType  = 'both'
if 'disabled'           not in st.session_state: st.session_state.disabled           = True
if 'ss_tb_aps_rght'     not in st.session_state: st.session_state.ss_tb_aps_rght     = 'tb_aps_test'
if 'ss_list_tt_options' not in st.session_state: st.session_state.ss_list_tt_options = [1, 2, 3, 4, 5, 600]
# if 'ss_this_tt       '  not in st.session_state: st.session_state.ss_this_tt          = 77

# if 'ss_this_orderBy  '  not in st.session_state: st.session_state.ss_this_orderBy    = 'tt'
if 'ss_showGraph'       not in st.session_state: st.session_state.ss_showGraph       = False
if 'ss_left_title'      not in st.session_state: st.session_state.ss_left_title      = 'nothingYet'
if 'ss_rght_title'      not in st.session_state: st.session_state.ss_rght_title      = 'nothingYet'
if 'ss_df_left   '      not in st.session_state: st.session_state.ss_df_left         = 'nothingYet'
if 'ss_df_rght   '      not in st.session_state: st.session_state.ss_df_rght         = 'nothingYet'

# it's in a widget but it gets called before the widget
if 'ss_makeDF'     not in st.session_state: st.session_state.ss_makeDF     = ''

#endregion

# DB CALLS and other functions =================================================
# list of tables to select strats from (on page load)
def db_tb_aps_ALL():
    sql = """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema='public'
        AND (table_name LIKE 'tb_aps_%_usdt%'
                OR 
             table_name LIKE 'tb_aps_%_aroon')
        ORDER BY table_name
        """
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
    return df_queryResults
# print(db_tb_aps_ALL())
# quit()
# list of strats to make buttons (coming from select left)
def db_tb_aps(dfBelow='dontShow'):
    bool_tp_GTE_sl = st.session_state.ss_bool_tp_GTE_sl
    this_winrate   = st.session_state.ss_this_winrate  
    this_tt        = st.session_state.ss_this_tt       
    this_return    = st.session_state.ss_this_return   
    str_stratType  = st.session_state.ss_str_stratType 
    this_orderBy   = st.session_state.ss_orderBy  

    # wrap table name
    thisTable_quotes = '"' + st.session_state.ss_tb_aps_left + '"'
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

    if st.session_state.ss_makeDF != '':
        # if pepe
        #     this_coin = "vc_symbol = 'u1000" + st.session_state.ss_makeDF.upper() + "USDT'" 
        this_coin = "vc_symbol = '" + st.session_state.ss_makeDF.upper() + "USDT'" 
    else:
        this_coin = '5 = 5'
    st.write('dfBelow:::', dfBelow)
    if dfBelow == 'dontShow':
        sql = """
            SELECT 
                "sn_stratToUse"                               as strat,
               "sn_atrMultiplierTP"                           as tp,
               "sn_atrMultiplierSL"                           as sl,
                "vc_symbol"                                   as coin
                ,ROUND("Win Rate [%]"::DECIMAL, 1)            as winrate
                ,"Total Trades"                               as tt
                ,ROUND("Total Return [%]"::DECIMAL, 2)        as return
                ,to_char("Total Trades" / ((substring("End" from 0 for position(' ' in "End"))::date - "Start"::date)::numeric /7), '0d9') as ttweek
            FROM 
                """ + thisTable_quotes + """
            WHERE 1=1                                                      --\n
                AND                       """ +     this_tp_GTE_sl +  """  --\n
                AND "Win Rate [%]"     >= """ + str(this_winrate)  +  """  --\n
                AND "Total Trades"     >= """ + str(this_tt     )  +  """  --\n
                AND "Total Return [%]" >= """ + str(this_return )  +  """  --\n
                AND                       """ +     this_stratType +  """  --\n
                AND                       """ +     this_coin      +  """  --\n
            ORDER BY
                """ + this_orderBy +  """
                DESC --\n
            LIMIT 101
            """    
    elif st.session_state.ss_makeDF != '':
        if dfBelow == 'all':
            this_coin = '4 = 4' #dummy
        else:
            this_coin = "vc_symbol = '" + dfBelow.upper() + "USDT'" 
        sql = """
            SELECT 
                "sn_stratToUse"                               as strat,
                "sn_atrMultiplierTP"            as tp,
                "sn_atrMultiplierSL"            as sl,
                "vc_symbol"                                     as coin
                ,to_char("Win Rate [%]"::DECIMAL, '990.9')    as winrate --working good in df
                ,"Total Trades"                               as tt
                
                --the problem must be in pandas, controlled by streamlit
                ,to_char("Total Return [%]"::DECIMAL, '990d99')        as r_to_char
                --,"Total Return [%]"                                  as return_dp 
                --,"Total Return [%]"::real                           as return_real
                ,"Total Return [%]"::numeric(5,2)                    as r_num5_2
                --,"Total Return [%]"::numeric(15,3)                    as return15_3
                --,pg_typeof("Total Return [%]"::real::numeric(15,2))             as return_type 
               
                , TRUNC("Profit Factor"::DECIMAL, 2)          as pf
                ,to_char("Max Drawdown [%]"::DECIMAL, '99d99')        as ddmax
                , substring("Max Drawdown Duration" from 0 for position(' ' in "Max Drawdown Duration"))::int as dddays
                ,"Start"                                                                                      as start
                ,substring("End" from 0 for position(' ' in "End"))                                           as end
                ,substring("End" from 0 for position(' ' in "End"))::date - "Start"::date                                  as days
                ,to_char((substring("End" from 0 for position(' ' in "End"))::date - "Start"::date)::numeric /7, '99D9')   as weeks --::numeric needed for decimals
                ,to_char("Total Trades" / ((substring("End" from 0 for position(' ' in "End"))::date - "Start"::date)::numeric /7), '0d9') as ttweek
            FROM 
                """ + thisTable_quotes + """
            WHERE 1=1                                                      
                AND  """ +  this_coin + """
            ORDER BY
                strat
                ,tp
                ,sl 
            """  
        # st.session_state.ss_makeDF = ''
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
    
    # avg/max/etc for tt sliders later
    sql_tt = """
        SELECT 
            ROUND(      MIN("Total Trades"                       )::DECIMAL, 1) as min,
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
    # "just before", st.session_state.ss_list_tt_options
    # "just before ss_bool_tp_GTE_sl:::", st.session_state.ss_bool_tp_GTE_sl
    # "just before ss_str_stratType:::", st.session_state.ss_str_stratType
    st.session_state.ss_list_tt_options = df_queryResults_tt.loc[0, :].values.tolist()
    # "just AFTER", st.session_state.ss_list_tt_options
    # "just AFTER ss_bool_tp_GTE_sl:::", st.session_state.ss_bool_tp_GTE_sl
    # "just AFTER ss_str_stratType:::", st.session_state.ss_str_stratType
    # sql
    # sql_tt

    engine.dispose() #not closing postgres connections
    # engine.close()
    return df_queryResults

# list of trades for dataframe above charts (coming from clicked button)============================
def db_tb_ta(leftOrRght):
    # wrap TABLE name and convert from aps to ta--------------------------------
    thisTable_aps_to_ta = 'noneYet'
    if leftOrRght == 'left':
        thisTable_aps_to_ta = st.session_state.ss_tb_aps_left.replace('aps', 'ta')
    elif leftOrRght == 'rght':
        thisTable_aps_to_ta = st.session_state.ss_tb_aps_rght.replace('aps', 'ta')
    else:
        thisTable_aps_to_ta = 'error1'
    thisTable_quotes_ta = '"' + thisTable_aps_to_ta + '"'
    # the COLUMN was previously put in session----------------------------------
    thisCustom = st.session_state.ss_columnStripped

    sql = """
        -- do this first because show max_connections; is only 100 and they're not being closed. see
        -- onenote:FATAL: sorry, too many clients already 
        SELECT pg_terminate_backend(pid) 
        FROM pg_stat_activity 
        WHERE 
            state = 'idle'
            AND
            state_change  < (SELECT NOW() - INTERVAL '5 minutes')
            AND
            query = 'ROLLBACK';
        SELECT 
            "Entry Timestamp"                                               as inDate
            ,"Exit Timestamp"                                               as outDate
            ,"PnL"::decimal(16,2)                                           as pnl
            ,to_char(SUM("PnL") OVER (ORDER BY "Exit Timestamp"), '999D99') as pnl_Cum
            --,"Column"
            --, translate("Column", '() ,''',  '')
        FROM 
            """ + thisTable_quotes_ta + """
        WHERE   
            1=1
            AND translate("Column", '() ,''',  '') = """ + thisCustom + """
        ORDER BY 
            inDate 
        --LIMIT 20
        """
    # print('sql::::::', sql)
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
    engine.dispose() #not closing postgres connections in original location, what about here?--nope
    return df_queryResults

# coming from clicked button========================================================================
def showCharts(strat, tp, sl, coin, buttonName):
    # common to BOTH columns ------------------------------
    this_sn_stratToUse = strat
    this_tp            = tp
    this_sl            = sl
    this_vc_coin       = coin
    thisTickangle      = -40

    title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + ", "  + this_vc_coin
    left_title = buttonName #+ ' -- ' + st.session_state.ss_tb_aps_left#[7:20]
    rght_title = buttonName #+ ' -- ' + st.session_state.ss_tb_aps_rght#[7:20]

    thisColumnStripped = "'" + this_sn_stratToUse + str(this_tp).strip() + str(this_sl).strip() + this_vc_coin + "'"
    st.write('thisColumnStripped thisColumnStripped:::', thisColumnStripped, 'this_sn_stratToUse:::', this_sn_stratToUse)
    st.session_state['ss_columnStripped'] = thisColumnStripped

    df_left = db_tb_ta('left')
    df_rght = db_tb_ta('rght')

    left_list_fromSeries_inDate  = df_left.indate #I guess you don't need list, then (.tolist(), df will do)
    indate_max_col1              = df_left.indate.max() #used only for 2nd chart
    left_list_fromSeries_pnl     = df_left.pnl.tolist() #you don't need .tolist(), df will do
    left_list_fromSeries_pnl_Cum = df_left.pnl_cum.tolist() 

    rght_list_fromSeries_inDate  = df_rght.indate 
    rght_list_fromSeries_pnl     = df_rght.pnl
    rght_list_fromSeries_pnl_Cum = df_rght.pnl_cum

    height = 425
    margins = dict(l=0, r=0, b=0, t=14)

    fig1 = go.Figure()
    # bars
    fig1.add_trace(
        go.Bar(
            x=left_list_fromSeries_inDate,
            y=left_list_fromSeries_pnl,
            showlegend=False,
            marker=dict(color = ['green' if p>0 else 'rgba(219, 10, 91, 1)' for p in left_list_fromSeries_pnl])
        )
    )
    # line
    fig1.add_trace(
        go.Scatter(
            x=left_list_fromSeries_inDate,
            y=left_list_fromSeries_pnl_Cum,
            showlegend=False,
            marker=dict(color='MediumPurple')
        )
    )
    # dots
    fig1.add_trace(
        go.Scatter(
            x=left_list_fromSeries_inDate,
            y=left_list_fromSeries_pnl_Cum,
            showlegend=False,
            marker=dict(color='cornflowerblue'),
            mode='markers'
        )
    )
    fig1.update_layout(margin=margins, height=height) #title=rght_title, 
    fig1.update_xaxes(tickangle=thisTickangle)
    # --------------------------------------------------------------------------
    fig2 = go.Figure()
    # bars
    fig2.add_trace(
        go.Bar(
            x=rght_list_fromSeries_inDate,
            y=rght_list_fromSeries_pnl,
            showlegend=False,
            marker=dict(color = ['green' if p>0 else 'rgba(219, 10, 91, 1)' for p in rght_list_fromSeries_pnl])
        )
    )
    # line
    fig2.add_trace(
        # go.Line(
        # go.scatter.Line(
        # go.layout.shape.Line(
        go.Scatter(
            x=rght_list_fromSeries_inDate,
            y=rght_list_fromSeries_pnl_Cum,
            showlegend=False,
            # marker=dict(color=['cornflowerblue' if d > '2023-01-01' else 'MediumPurple'         for d in rght_list_fromSeries_inDate]), doesn't work
            # mode='markers'
        )
    )
    # can't change color of line so I'm overlaying a scatteer-->really?...where?
    # dots
    fig2.add_trace(
        # go.Line(
        # go.layout.shape.Line(
        go.Scatter(
            x=rght_list_fromSeries_inDate,
            y=rght_list_fromSeries_pnl_Cum,
            showlegend=False,
            marker=dict(color=['yellow' if d > indate_max_col1 else 'MediumPurple'         for d in rght_list_fromSeries_inDate]),
            mode='markers'
        )
    )
    fig2.update_layout(margin=margins, height=height)
    fig2.update_xaxes(tickangle=thisTickangle)

    # to open the floodgates
    st.session_state.ss_fig1 = fig1
    st.session_state.ss_fig2 = fig2
    st.session_state.ss_left_title = left_title
    st.session_state.ss_rght_title = rght_title
    st.session_state.ss_showGraph = True
    # st.session_state.ss_makeDF = ''


# after a param is changed, gotta reload charts with new strat from new strat 
# list, so the current displayed ones become stale
def hideCharts():
    st.session_state.ss_showGraph = False

# enable tt slider only after table is SELECTed, and avg/max gotten (at the 
# second part of db_tb_aps() above)
def enableTTslider():
    st.session_state.disabled = False #SO 73882954
    
    # and incidentally, hide charts since table changed
    hideCharts()
def disableTTslider():
    st.session_state.disabled = True #SO 73882954


#region: COLUMNS ===================================================================================
col1, col2 = st.columns(2)
with col1:
    SELECT_tb_aps_left = st.selectbox(label='Select table used to get list of strats and for the left:', options= (db_tb_aps_ALL()), index=0, on_change=enableTTslider)#
with col2:
    SELECT_tb_aps_rght = st.selectbox(label='Select table for right:'                                  , options= (db_tb_aps_ALL()), index=0, on_change=hideCharts)
    if SELECT_tb_aps_rght != 'tb_aps_test':
        # set RIGHT session var for later use in charts
        st.session_state.ss_tb_aps_rght = SELECT_tb_aps_rght

if st.session_state.ss_showGraph:
    # COLUMN 1 -----------------------------------------
    with col1:
        with st.expander(label=st.session_state.ss_left_title, expanded=False):
            st.write(db_tb_ta('left'))
        st.plotly_chart(st.session_state.ss_fig1, use_container_width=True)
    # COLUMN 2 -----------------------------------------
    with col2:
        with st.expander(label=st.session_state.ss_rght_title, expanded=False):
            st.write(db_tb_ta('rght'))
        st.plotly_chart(st.session_state.ss_fig2, use_container_width=True)
#endregion

#region: PARAMS=====================================================================================
st.sidebar.radio("label_tpGTEsl", ('tpGTEsl', 'tp_LT_sl'), key='ss_bool_tp_GTE_sl', horizontal=True, label_visibility="collapsed", index=1, on_change=hideCharts)
sCol1, sCol2 = st.sidebar.columns(2) 
with sCol1: 
    this_winrate   = st.number_input("label_winerate", key="ss_this_winrate", value=68   , min_value=0, max_value=100, step=5, label_visibility="collapsed", on_change=enableTTslider)
    'winrate'
with sCol2: 
    this_return    = st.number_input("label_return"  , key="ss_this_return" , value=10.00, min_value=-1000.00, max_value=1000.0, step=5.00, label_visibility="collapsed", on_change=hideCharts)
    'return'

ss_list_tt_options = st.session_state.ss_list_tt_options

tt_names = ['min', 'mode', 'avg', 'avgModeMax', 'avgAvgMax', 'max']
this_tt = st.sidebar.select_slider(label="label_tt", options=st.session_state.ss_list_tt_options, value=st.session_state.ss_list_tt_options[4],  key='ss_this_tt', disabled=st.session_state.disabled, label_visibility="collapsed", on_change=hideCharts)
s2Col1, s2Col2 = st.sidebar.columns([2,1])
with s2Col1: 
    st.write('min', 'mode', 'avg', 'avgModeMax', 'avgAvgMax', 'max')
with s2Col2: 
    st.markdown(f':violet[{tt_names[ss_list_tt_options.index(this_tt)]}]')
st.sidebar.radio("label_stratType", ('trio', 'quad', 'both'), key='ss_str_stratType', horizontal=True, label_visibility="collapsed", index=2, on_change=hideCharts)
st.sidebar.radio("label_orderBy", ('winrate', 'return', 'tt', 'coin', 'TP', 'SL'), key='ss_orderBy', horizontal=True, label_visibility="collapsed", index=0)#, on_change=hideCharts
#endregion PARAMS

# st.write('text_makeDF:::', text_makeDF)
import uuid
#region: BUTTONS====================================================================================
if SELECT_tb_aps_left != 'tb_aps_test':
    # set LEFT session var for later *additional* use in charts
    st.session_state.ss_tb_aps_left = SELECT_tb_aps_left
    # (ss_tb_aps_rght is set under its own )SELECT

    # call function to get list of strats for this time window, which is in 
    # session
    df_strats = db_tb_aps()
    st.sidebar.write(len(df_strats))
    if len(df_strats) == 0:
        st.sidebar.markdown(f':violet[df returned from *{st.session_state.ss_tb_aps_left}* was empty]')

    for i in range(0, len(df_strats)):
        this_strat   = df_strats.iloc[i][0]
        this_tp      = df_strats.iloc[i][1]
        this_sl      = df_strats.iloc[i][2]
        this_coin    = df_strats.iloc[i][3]
        this_winrate = df_strats.iloc[i][4]
        this_tt      = df_strats.iloc[i][5] 
        this_return  = df_strats.iloc[i][6]
        this_ttweek  = df_strats.loc[i]['ttweek']

        if 'cont' not in  this_strat and 'revs' not in this_strat:
            buttonName = (this_strat + '_' + str(this_tp).strip() + '_' + str(this_sl).strip() + '_' + this_coin + ' (' + str(this_winrate) + '% $' + str(this_return) + ') ' +  str(this_ttweek) + 'tt/wk')
        else:
            buttonName = (this_strat + '_' + str(this_tp).strip() + '_' + str(this_sl).strip() + '_' + this_coin + ' (' + str(this_winrate) + '% $' + str(this_return) + ') ' +  str(this_ttweek) + 'tt/wk')

        button_stratClicked = st.sidebar.button(label=buttonName, on_click=showCharts, args=(this_strat, this_tp, this_sl, this_coin, buttonName))

        # if button_stratClicked:
        #     st.write('bottoms of buttons')
        #     buttonName
        #     button_stratClicked
#endregion BUTTONS--------------------------------------------------------------

text_makeDF = st.text_input("label_df_all", key='ss_makeDF')#, label_visibility="collapsed"
st.write('text_makeDF:::', text_makeDF)
if text_makeDF != '':
    # st.session_state.ss_makeDF = text_makeDF
    df_thisCoinsStrats = db_tb_aps(text_makeDF)
    st.write('len of df_thisCoinsStrats =', len(df_thisCoinsStrats))
    df_thisCoinsStrats
    # text_makeDF = ''
# else:
#     st.session_state.ss_text_makeDF = ''
    # for i in range(0, len(df_thisCoinsStrats)):
    #     this_strat   = df_thisCoinsStrats.iloc[i][0]
    #     this_tp      = df_thisCoinsStrats.iloc[i][1]
    #     this_sl      = df_thisCoinsStrats.iloc[i][2]
    #     this_coin    = df_thisCoinsStrats.iloc[i][3]
    #     this_winrate = df_thisCoinsStrats.iloc[i][4]
    #     this_tt      = df_thisCoinsStrats.iloc[i][5]
    #     this_return  = df_thisCoinsStrats.iloc[i][6]
    #     this_ttweek  = df_thisCoinsStrats.loc[i]['ttweek']

    #     st.write(this_strat + '_' + this_tp.strip() + '_' + this_sl.strip() + '_' + this_coin + ' (' + str(this_winrate) + '% $' + str(this_return) + ') ' +  str(this_ttweek) + 'tt/wk')



# st.write("sessionState bottom of page::", st.session_state)
import atexit
import datetime

def exit_handler():
    print("Streamlit app is stopping...", datetime.datetime.now())
atexit.register(exit_handler)
close_all_sessions()
