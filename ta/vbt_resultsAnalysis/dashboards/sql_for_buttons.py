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
#region: sidebar fixes css
st.markdown(f'<style>' +
            f'P{{font-size: 13px}}                                                  ' +
            f'div[data-testid="stVerticalBlock"]{{   gap:0px;      }}        ' +
            f'</style>'
, unsafe_allow_html=True) 
# endregion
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

    # LEFTNAV ======================================================================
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
        button1Response = st.sidebar.button(buttonName, on_click=fn_whichStrat, args=(this_strat, this_tp, this_sl, this_coin), type="secondary", use_container_width=False)
        # button1Response = st.sidebar.button('quad_short_rrrr, 2, 7, KAVA', on_click=fn_updateVars, args=('quad_short_rrrr', 2, 7, 'KAVA'))

fn_whichStrat()
