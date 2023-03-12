import streamlit as st
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
import config_ta
import pandas as pd
from sqlalchemy import create_engine, text
import plotly.graph_objects as go

# sqlalchemy for dataframe -----------------------------------------------------
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine = create_engine(connection_SQLAlchemy)

# common to BOTH columns =======================================================
#region: vars
# build this: '(''trio_short_rrr'', 2, 7, ''EOS'')'   
this_sn_stratToUse = 'quad_long_gggg'
this_tp            = 2
this_sl            = 8
this_vc_coin       = 'AXS'
def fn_updateVars(strat, tp, sl, coin):
    this_sn_stratToUse = strat
    this_tp            = tp
    this_sl            = sl
    this_vc_coin       = coin

    thisColumn = "'(''" + this_sn_stratToUse + "'', " + str(this_tp)  + ", " + str(this_sl) + ", ''" + this_vc_coin + "'')'" 
    #endregion

    # COLUMN 1 =====================================================================
    #region: sql query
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
    #endregion
    #region: sql results--3 params
    # sqlalchemy/dataframe-----------------------------------------------------
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
    list_fromSeries_inDate  = df_queryResults.indate #I guess you don't need list, then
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
            marker=dict(color = ['green' if x>0 else 'rgba(219, 10, 91, 1)' for x in list_fromSeries_pnl])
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
    title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + " ," + this_vc_coin 
    fig1.update_layout(title=title, height=425)
    # fig1.show() # for py, not st
    st.plotly_chart(fig1, use_container_width=True)
    #endregion

    # COLUMN 2 =====================================================================
    #region: sql query
    sql = """
        SELECT 
            LEFT("Entry Timestamp", 10)         inDate
            ,ROUND("PnL"::DECIMAL, 2)            pnl
            ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
        FROM 
            "tb_ta_221109_230301_preLive_onlyRelevantParams"
        WHERE   
            "Column" = """ + thisColumn + """
        ORDER BY 
            inDate 
        """
    #endregion
    #region: sql results--3 params
    # sqlalchemy/dataframe-----------------------------------------------------
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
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
            marker=dict(color = ['green' if x>0 else 'red' for x in list_fromSeries_pnl])
        )
    )
    fig2.add_trace(
        go.Scatter(
            x=list_fromSeries_inDate,
            y=list_fromSeries_pnl_Cum,
            showlegend=False,
            marker=dict(color='cornflowerblue')
        )
    )
    title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + " ," + this_vc_coin 
    fig2.update_layout(title=title, height=425)
    # fig2.show() # for py, not st
    st.plotly_chart(fig2, use_container_width=True)
    #endregion


# LEFTNAV ======================================================================
button1Response = st.sidebar.button('quad_long_gggg, 2, 8, AXS', on_click=fn_updateVars, args=('quad_long_gggg', 2, 8, 'AXS'), type="secondary", use_container_width=True)
button1Response = st.sidebar.button('quad_short_rrrr, 2, 7, KAVA', on_click=fn_updateVars, args=('quad_short_rrrr', 2, 7, 'KAVA'), type="secondary", use_container_width=True)
button1Response = st.sidebar.button('qudad_short_rrrr, 2, 7, KAVA', on_click=fn_updateVars, args=('quad_short_rrrr', 2, 7, 'KAVA'), type="secondary", use_container_width=True)