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

#region: initialize session defaults for strat list query (tb_aps) =============
if 'ss_bool_tp_GTE_sl' not in st.session_state: st.session_state.ss_bool_tp_GTE_sl = True
if 'ss_this_winrate  ' not in st.session_state: st.session_state.ss_this_winrate   = 67.0
if 'ss_this_tt       ' not in st.session_state: st.session_state.ss_this_tt        = 19
if 'ss_this_return   ' not in st.session_state: st.session_state.ss_this_return    = 20.00
if 'ss_str_stratType ' not in st.session_state: st.session_state.ss_str_stratType  = 'both'
if 'ss_this_orderBy  ' not in st.session_state: st.session_state.ss_this_orderBy   = 'tt'
#endregion


# DB CALLS =====================================================================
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
    bool_tp_GTE_sl = st.session_state.ss_bool_tp_GTE_sl
    this_winrate   = st.session_state.ss_this_winrate  
    this_tt        = st.session_state.ss_this_tt       
    this_return    = st.session_state.ss_this_return   
    str_stratType  = st.session_state.ss_str_stratType 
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
            ,substring("End" from 0 for position(' ' in "End"))      
        FROM 
            """ + thisTable_quotes + """
        WHERE 1=1
            AND                       """ +     this_tp_GTE_sl +  """
            AND "Win Rate [%]"     >= """ + str(this_winrate)  +  """
            AND "Total Trades"     >= """ + str(this_tt     )  +  """ 
            AND "Total Return [%]" >= """ + str(this_return )  +  """
            AND                       """ +     this_stratType +  """ 
        ORDER BY
            """ + this_orderBy +  """
            DESC 
        LIMIT 100
        """
    
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
    return df_queryResults

# list of trades for charts (coming from clicked button)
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
        SELECT 
            LEFT("Entry Timestamp", 10)                                     as inDate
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
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
    return df_queryResults

# handle strat string building for tb_ta query for charts
def showCharts(strat, tp, sl, coin):
    col1, col2 = st.columns(2)
    # common to BOTH columns ------------------------------
    this_sn_stratToUse = strat
    this_tp            = tp
    this_sl            = sl
    this_vc_coin       = coin
    thisTickangle      = -40

    title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + ", "  + this_vc_coin
    left_title = title + ' -- ' + st.session_state.ss_tb_aps_left#[7:20]
    rght_title = title + ' -- ' + st.session_state.ss_tb_aps_rght#[7:20]

    thisColumnStripped = "'" + this_sn_stratToUse + str(this_tp).strip() + str(this_sl).strip() + this_vc_coin + "'"
    st.write('thisColumnStripped thisColumnStripped:::', thisColumnStripped)
    st.session_state['ss_columnStripped'] = thisColumnStripped

    df_left = db_tb_ta('left')
    df_rght = db_tb_ta('rght')
    return df_left, df_rght

#region: COLUMNS ===============================================================
def showCharts(strat, tp, sl, coin):
    col1, col2 = st.columns(2)
    # common to BOTH columns ------------------------------
    this_sn_stratToUse = strat
    this_tp            = tp
    this_sl            = sl
    this_vc_coin       = coin
    thisTickangle      = -40

    title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + ", "  + this_vc_coin
    left_title = title + ' -- ' + st.session_state.ss_tb_aps_left#[7:20]
    rght_title = title + ' -- ' + st.session_state.ss_tb_aps_rght#[7:20]

    thisColumnStripped = "'" + this_sn_stratToUse + str(this_tp).strip() + str(this_sl).strip() + this_vc_coin + "'"
    st.write('thisColumnStripped thisColumnStripped:::', thisColumnStripped)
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
    margins = dict(l=0, r=0, b=0, t=0)

#region: charts
    fig1 = go.Figure()
    fig1.add_trace(
        go.Bar(
            x=left_list_fromSeries_inDate,
            y=left_list_fromSeries_pnl,
            showlegend=False,
            marker=dict(color = ['green' if p>0 else 'rgba(219, 10, 91, 1)' for p in left_list_fromSeries_pnl])
        )
    )
    fig1.add_trace(
        go.Scatter(
            x=left_list_fromSeries_inDate,
            y=left_list_fromSeries_pnl_Cum,
            showlegend=False,
            marker=dict(color='MediumPurple')
        )
    )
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
    
    fig2 = go.Figure()
    fig2.add_trace(
        go.Bar(
            x=rght_list_fromSeries_inDate,
            y=rght_list_fromSeries_pnl,
            showlegend=False,
            marker=dict(color = ['green' if p>0 else 'rgba(219, 10, 91, 1)' for p in rght_list_fromSeries_pnl])
        )
    )
    fig2.add_trace(
        go.Line(
            x=rght_list_fromSeries_inDate,
            y=rght_list_fromSeries_pnl_Cum,
            showlegend=False,
            # marker=dict(color=['cornflowerblue' if d > '2023-01-01' else 'MediumPurple'         for d in rght_list_fromSeries_inDate]), doesn't work
            # mode='markers'
        )
    )
    # can't change color of line so I'm overlaying a scatteer
    fig2.add_trace(
        go.Line(
            x=rght_list_fromSeries_inDate,
            y=rght_list_fromSeries_pnl_Cum,
            showlegend=False,
            marker=dict(color=['yellow' if d > indate_max_col1 else 'MediumPurple'         for d in rght_list_fromSeries_inDate]),
            mode='markers'
        )
    )
    fig2.update_layout(margin=margins, height=height)
    fig2.update_xaxes(tickangle=thisTickangle)

    # COLUMN 1 =================================================================
    with col1:
        with st.expander(label=left_title, expanded=False):
            st.write(df_left)
        st.plotly_chart(fig1, use_container_width=True)
    # COLUMN 2 =================================================================
    with col2:
        with st.expander(label=rght_title, expanded=False):
            st.write(df_rght)
        st.plotly_chart(fig2, use_container_width=True)
#endregion charts
#endregion COLUMNS
#region: LEFTNAV ===============================================================
SELECT_tb_aps_left = st.sidebar.selectbox(label='Select table used to get list of strats and for the left:', options= (db_tb_aps_ALL()), index=15)
SELECT_tb_aps_rght = st.sidebar.selectbox(label='Select table for right:'                                  , options= (db_tb_aps_ALL()), index=15)
#region: BUTTONS----------------------------------------------------------------
if SELECT_tb_aps_left != 'tb_aps_test':
    # set left session var for later *additional* use in charts
    st.session_state.ss_tb_aps_left = SELECT_tb_aps_left

    # call function to get list of strats for this time window, which is in 
    # session
    df_strats = db_tb_aps()
    if len(df_strats) == 0:
        st.sidebar.markdown(f':violet[df returned from *{st.session_state.ss_tb_ta_left}* was empty]')

    for i in range(0, len(df_strats)):
        this_strat   = df_strats.iloc[i][0]
        this_tp      = df_strats.iloc[i][1]
        this_sl      = df_strats.iloc[i][2]
        this_coin    = df_strats.iloc[i][3]
        this_winrate = df_strats.iloc[i][4]
        this_tt      = df_strats.iloc[i][5]
        this_return  = df_strats.iloc[i][6]
        this_pf      = df_strats.iloc[i][7]
        this_ddmax   = df_strats.iloc[i][8]
        this_dddays  = df_strats.iloc[i][9]

        buttonName = (this_strat + '_' + this_tp.strip() + '_' + this_sl.strip() + '_' + this_coin + ' (' + str(this_winrate) + '% $' + str(this_return) + ')')
        button_stratClicked = st.sidebar.button(label=buttonName, on_click=showCharts, args=(this_strat, this_tp, this_sl, this_coin))

        # if button_stratClicked:
        #     st.write('bottoms of buttons')
        #     buttonName
        #     button_stratClicked
#endregion BUTTONS--------------------------------------------------------------

if SELECT_tb_aps_rght != 'tb_aps_test':
    # set RIGHT session var for later use in charts
    st.session_state.ss_tb_aps_rght = SELECT_tb_aps_rght

# st.write("end LEFTNAV vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
#endregion LEFTNAV 

st.write("sessionState bottom of page::", st.session_state)

# --- HIDE STREAMLIT STYLE ---
# hide_st_style = """
#             <style>
#             #MainMenu {display: none;}
#             footer {visibility: collapse;}
#             header {display: none;}
#             </style>
#             """
# st.markdown(hide_st_style, unsafe_allow_html=True)
# still takes up space SO:42252682




# if 'SELECT_tb_aps_left' not in st.session_state:
#     st.session_state.ss_tb_aps_left = 'no tb_aps_left selected'
#     st.session_state.ss_tb_aps_rght = 'no tb_aps_rght selected'
#     st.session_state.ss_strat       = 'none'
