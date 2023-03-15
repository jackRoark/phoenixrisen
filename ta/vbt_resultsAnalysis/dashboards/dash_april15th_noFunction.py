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
    st.session_state.ss_columnStripped          = 'none'
# st.write("sessionState after initialize::", st.session_state)
# db calls =====================================================================
def dbQueryGetDF(thisTable, thisCustom):
    sql = """
        SELECT 
            LEFT("Entry Timestamp", 10)                                     as inDate
            ,"PnL"::decimal(16,2)                                           as pnl
            ,to_char(SUM("PnL") OVER (ORDER BY "Exit Timestamp"), '999D99') as pnl_Cum
            --,"Column"
            --, translate("Column", '() ,''',  '')
        FROM 
            """ + thisTable + """
        WHERE   
            1=1
            AND translate("Column", '() ,''',  '') = """ + thisCustom + """
        ORDER BY 
            inDate 
        --LIMIT 20
        """
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
    return df_queryResults


#region: COLUMNS ===============================================================
# COLUMNS ======================================================================
def showCharts(strat, tp, sl, coin, dbLeft='"tb_ta_220811_230102_inSample"', dbRght='"tb_ta_221109_230301_preLive_allParams"'):
    # st.write("start showCharts()vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
    col1, col2 = st.columns(2)
    # col1.write('col1----------------------------------------------------------')
    # col2.write('col2----------------------------------------------------------')
    # common to BOTH columns =======================================================
    this_sn_stratToUse = strat
    this_tp            = tp
    this_sl            = sl
    this_vc_coin       = coin
    thisTickangle      = -40

    title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + ", "  + this_vc_coin
    left_title = title + ' -- ' + dbLeft[7:20]
    rght_title = title + ' -- ' + dbRght[7:20]
    thisColumnStripped = "'" + this_sn_stratToUse + str(this_tp).strip() + str(this_sl).strip() + this_vc_coin + "'"
    # st.write('thisColumnStripped thisColumnStripped:::', thisColumnStripped)
    st.session_state['ss_columnStripped'] = thisColumnStripped

    df_left = dbQueryGetDF(dbLeft, st.session_state.ss_columnStripped)
    df_rght = dbQueryGetDF(dbRght, st.session_state.ss_columnStripped)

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
#endregion

    # COLUMN 1 =================================================================
    with col1:
        # st.write("start col1 vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
        with st.expander(label=left_title, expanded=False):
            st.write(df_left)
        # st.write(dbLeft)
        st.plotly_chart(fig1, use_container_width=True)
        # st.write("end col1   vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
    # COLUMN 2 =================================================================
    with col2:
        # st.write("start col1 vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
        with st.expander(label=rght_title, expanded=False):
            st.write(df_rght)
        # st.write(dbRght)
        st.plotly_chart(fig2, use_container_width=True)
        # st.write("end col1   vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")

    # st.write("end showCharts() ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")

#endregion
#region: LEFTNAV ===============================================================
# LEFTNAV ======================================================================
# st.write("start LEFTNAV vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
# SELECT BOX table used to get list of strats
SELECT_tb_aps = st.sidebar.selectbox(label='Select table used to get list of strats:', options= ('see below', 'tb_aps_220811_230102_inSample', 'tb_aps_220916_230207_inSample', 'tb_aps_221109_230111'))
# st.sidebar.write('You selected:', SELECT_tb_aps)
# AFTER tb_aps DB for list of strats has been SELECTED, show list
if SELECT_tb_aps != 'see below':
#region: BUTTONS
    st.session_state.ss_SELECT_tb_aps = SELECT_tb_aps
    # st.sidebar.write("sessionState AFTER SELECTION::", st.session_state)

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

        # if button_stratClicked:
        #     st.write('bottoms of buttons')
        #     buttonName
        #     button_stratClicked

# st.write("end LEFTNAV vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
#endregion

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