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

col1, col2 = st.columns(2)
st.col1.write('col1----')
st.col2.write('col2----')
def fn_updateVars(strat, tp, sl, coin):
    # common to BOTH columns =======================================================
    this_sn_stratToUse = strat
    this_tp            = tp
    this_sl            = sl
    this_vc_coin       = coin
    thisTickangle = -40

    thisColumn = "'(''" + this_sn_stratToUse + "'', " + str(this_tp)  + ", " + str(this_sl) + ", ''" + this_vc_coin + "'')'" 
    title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + " , *" + this_vc_coin 
    thisColumn
    # COLUMN 1 =================================================================
    with col1:
        #region: sql query
        sql = """
            SELECT 
                LEFT("Entry Timestamp", 10)         inDate
                ,ROUND("PnL"::DECIMAL, 2)            pnl
                ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
            FROM 
                "tb_ta_220811_230102_inSample"
           --WHERE   
           --    "Column" = """ + thisColumn + """
            ORDER BY 
                inDate 
            LIMIT 10
            """
        sql
        #endregion
        #region: sql results--3 params
        # sqlalchemy/dataframe-----------------------------------------------------
        df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
        df_queryResults
        list_fromSeries_inDate  = df_queryResults.indate #I guess you don't need list, then
        indate_max_col1         = df_queryResults.indate.max() 
        list_fromSeries_pnl     = df_queryResults.pnl.tolist() 
        list_fromSeries_pnl_Cum = df_queryResults.pnl_cum.tolist() 
        #endregion
        #region: graph
        fig1 = go.Figure()
        fig1.add_trace(
            go.Bar(
                x=list_fromSeries_inDate,
                y=list_fromSeries_pnl,
                showlegend=False,
                marker=dict(color = ['green' if p>0 else 'rgba(219, 10, 91, 1)' for p in list_fromSeries_pnl])
            )
        )
        fig1.add_trace(
            go.Scatter(
                x=list_fromSeries_inDate,
                y=list_fromSeries_pnl_Cum,
                showlegend=False,
                marker=dict(color='MediumPurple')
            )
        )
        fig1.add_trace(
            go.Scatter(
                x=list_fromSeries_inDate,
                y=list_fromSeries_pnl_Cum,
                showlegend=False,
                marker=dict(color='cornflowerblue'),
                mode='markers'
            )
        )
        fig1.update_layout(title=title, height=425)
        fig1.update_xaxes(tickangle=thisTickangle)
        # fig1.show() # for py, not st
        st.plotly_chart(fig1, use_container_width=True)
        #endregion

    # COLUMN 2 =================================================================
    with col2:
        #region: sql query
        sql = """
            SELECT 
                LEFT("Entry Timestamp", 10)         inDate
                ,ROUND("PnL"::DECIMAL, 2)            pnl
                ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
            FROM 
                "tb_ta_221109_230301_preLive_onlyRelevantParams"
           --WHERE   
           --    "Column" = """ + thisColumn + """
            ORDER BY 
                inDate 
            LIMIT 10
            """
        #endregion
        #region: sql results--3 params
        # sqlalchemy/dataframe-----------------------------------------------------
        df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
        df_queryResults
        list_fromSeries_inDate  = df_queryResults.indate #I guess you don't need list, then
        list_fromSeries_pnl     = df_queryResults.pnl.tolist() 
        list_fromSeries_pnl_Cum = df_queryResults.pnl_cum.tolist() 
        #endregion
        #region: graph
        fig2 = go.Figure()
        fig2.add_trace(
            go.Bar(
                x=list_fromSeries_inDate,
                y=list_fromSeries_pnl,
                showlegend=False,
                marker=dict(color = ['green'        if p > 0            else 'rgba(219, 10, 91, 1)' for p in list_fromSeries_pnl])
            )
        )
        fig2.add_trace(
            go.Line(
                x=list_fromSeries_inDate,
                y=list_fromSeries_pnl_Cum,
                showlegend=False,
                # marker=dict(color=['cornflowerblue' if d > '2023-01-01' else 'MediumPurple'         for d in list_fromSeries_inDate]), doesn't work
                # mode='markers'
            )
        )
        # can't change color of line so I'm overlaying a scatteer
        fig2.add_trace(
            go.Line(
                x=list_fromSeries_inDate,
                y=list_fromSeries_pnl_Cum,
                showlegend=False,
                marker=dict(color=['yellow' if d > indate_max_col1 else 'MediumPurple'         for d in list_fromSeries_inDate]),
                mode='markers'
            )
        )
        fig2.update_layout(title=title, width=1000, height=425)
        fig2.update_xaxes(tickangle=thisTickangle)
        st.plotly_chart(fig2, use_container_width=True)
        #endregion



# LEFTNAV ======================================================================
def fn_whichStrat(
                    bool_tp_GTE_sl=True, 
                    this_winrate=67.0, 
                    this_tt=19, 
                    this_return=20.00, 
                    str_stratType='quad', 
                    this_orderBy='tt'):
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

        buttonName = (this_strat + '_' + this_tp.strip() + '_' + this_sl.strip() + '_' + this_coin + 
                    ' (' + str(this_winrate) + '% $' + str(this_return) + ')')
        # print(buttonName)
        button1Response = st.sidebar.button(buttonName, on_click=fn_updateVars, args=(this_strat, this_tp, this_sl, this_coin), type="secondary", use_container_width=False)
        # button1Response = st.sidebar.button('quad_short_rrrr, 2, 7, KAVA', on_click=fn_updateVars, args=('quad_short_rrrr', 2, 7, 'KAVA'))

# coming soon: widget
# fn_whichStrat()

button1Response = st.button("five", on_click=fn_whichStrat)
       