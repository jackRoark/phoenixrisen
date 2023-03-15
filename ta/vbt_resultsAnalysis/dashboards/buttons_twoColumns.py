import streamlit as st
st.set_page_config(layout="wide")
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
import config_ta
import pandas as pd
from sqlalchemy import create_engine, text
import plotly.graph_objects as go

#region: sidebar fixes css
st.markdown(f'<style>' +
            f'P{{font-size: 13px}}                                                  ' +
            # f'BUTTON{{padding:0px 0px 0px 0px;gap: 0px;border:10px solid white}}                                                  ' +
            f'div[data-testid="stVerticalBlock"]{{   gap:0px;      }}        ' +
            # f'div[data-testid="stMarkdownContainer"]{{ border:0px solid white;  gap: 0rem;  padding:0px 0px 0px 0px ; margin:0px 0px -15px 0px;   }}        ' +
            # f'section[data-testid="stSidebar"] div.stButton  {{margin:0px 0px 0px 0px;}}' +
            # f'section[data-testid="stMarkdownContainer"] div.stButton  {{margin:0px 0px 0px 0px;}}' +
            # f'section[data-testid="stSidebar"] div.stButton {{padding:0px;gap: 0px;}}' +
            # f'.css-1vencpc, .css-1eclf43{{min-width: 177px;border:0px solid green;}}' +
            # outer box
            # f'.css-1vq4p4l{{padding:0px 0px 0px 0px;border:0px solid white;}}' +
            # f'.css-f8u1n5{{gap:0px;border:0px solid white; }}' +
            # f'.row-widget stButton, .css-z09lfk{{border:0px solid white;display: block;background: rgb(0, 0, 0);padding:5px 5px 5px 5px;gap: 100px}}' +
            # f'.row-widget stButton,.css-z09lfk{{border:0px solid green;display: block;background: rgb(0, 0, 0);background: rgb(0, 0, 0)}}' +
            # f'.css-1lw3aah{{gap:0px}}' +
            # f'.css-120qnkp{{display: block;border:0px solid white;;}}' +
            # f'.css-13zkpte{{display: block;border:0px solid white;}}' +
            # f'.css-169ubvz{{display: block;border:0px solid white;}}' +
            # f'.stButton{{border:0px solid white;padding:0px 0px 0px 0px }}' +
            # f'div.row-widget.stButton {{ border: 1px solid yellow; border-radius:20px 20px 20px 20px; }}' +
            # f'.element-container css-12o4mgw e1tzin5v3,.css-1fv8s86 e16nr0p34{{border:0px solid white;display: block;background: rgb(0, 0, 0);padding:0px 0px 0px 0px;gap: 100px}}' +
            f'</style>'
, unsafe_allow_html=True) 
# st.markdown("""
# <style>
#     P{font-size: 13px}
#     .css-1fv8s86 e16nr0p34 {padding:0px 0px 0px 0px;border:0px solid white; 
#         border: 0px solid green;
#         box-shadow: none;
#         }
#     .stButton button:hover {padding:0px 0px 0px 0px;border:0px solid white; 
#         background-color:#ffffff;
#         color: black;
#         box-shadow: none;
#         }
#     .css-2trqyj:focus:not(:active) {padding:0px 0px 0px 0px;border:0px solid white; 
#         border-color: yellow;
#         box-shadow: none;
#         color: purple;
#         background-color: #ffffff ;
#         }
#     .css-2trqyj:focus:(:active) {padding:0px 0px 0px 0px;border:0px solid white; 
#         border-color: #ffffff;
#         box-shadow: none;
#         color:red;
#         background-color: #ffffff;
#         }
#     .css-2trqyj:focus:active){padding:0px 0px 0px 0px;border:0px solid white; 
#         background-color: #ffffff;
#         border-color: #ffffff;
#         box-shadow: none;
#         color: #ffffff;
#         background-color: #ffffff;
#         }
# </style>
# """, unsafe_allow_html=True)
# endregion
# sqlalchemy for dataframe -----------------------------------------------------
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine = create_engine(connection_SQLAlchemy)

col1, col2 = st.columns(2)
# common to BOTH columns =======================================================
#region: vars
# build this: '(''trio_short_rrr'', 2, 7, ''EOS'')'   
this_sn_stratToUse = 'quad_long_gggg'
this_tp            = 2
this_sl            = 8
this_vc_coin       = 'AXS'
thisTickangle = -40
def fn_updateVars(strat, tp, sl, coin):
    this_sn_stratToUse = strat
    this_tp            = tp
    this_sl            = sl
    this_vc_coin       = coin

    thisColumn = "'(''" + this_sn_stratToUse + "'', " + str(this_tp)  + ", " + str(this_sl) + ", ''" + this_vc_coin + "'')'" 
    thisColumn
    #endregion

    # COLUMN 1 =====================================================================
    with col1:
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
        title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + " ," + this_vc_coin 
        fig1.update_layout(title=title, height=425)
        fig1.update_xaxes(tickangle=thisTickangle)
        # fig1.show() # for py, not st
        st.plotly_chart(fig1, use_container_width=True)
        #endregion

    # COLUMN 2 =====================================================================
    with col2:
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
        title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + " ," + this_vc_coin 
        fig2.update_layout(title=title, width=1000, height=425)
        fig2.update_xaxes(tickangle=thisTickangle)
        st.plotly_chart(fig2, use_container_width=True)
        #endregion

# LEFTNAV ======================================================================
button1Response = st.sidebar.button('quad_long_gggg, 2, 8, AXS', on_click=fn_updateVars, args=('quad_long_gggg', 2, 8, 'AXS'), type="secondary", use_container_width=False)
button1Response = st.sidebar.button('quad_short_rrrr, 2, 7, KAVA', on_click=fn_updateVars, args=('quad_short_rrrr', 2, 7, 'KAVA'), type="secondary", use_container_width=False)
button1Response = st.sidebar.button('qudad_short_rrrr, 2, 7, KAVA', on_click=fn_updateVars, args=('quad_short_rrrr', 2, 7, 'KAVA'), type="secondary", use_container_width=False)
