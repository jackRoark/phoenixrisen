# show graph in python, not streamlit
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
import config_ta
import pandas as pd
from sqlalchemy import create_engine, text
import plotly.graph_objects as go

# sqlalchemy for dataframe -----------------------------------------------------
# (note I'm not importing above, nor using 'text' function (with 'from 
# sqlalchemy import create_engine, text') for sql string)
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine = create_engine(connection_SQLAlchemy)

# build this: '(''trio_short_rrr'', 2, 7, ''EOS'')'   
this_sn_stratToUse = 'trio_short_rrr'
this_tp            = 2
this_sl            = 7
this_vc_coin       = 'EOS'
thisColumn = "'(''" + this_sn_stratToUse + "'', " + str(this_tp)  + ", " + str(this_sl) + ", ''" + this_vc_coin + "'')'" 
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

# sqlalchemy/dataframe-----------------------------------------------------
df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
list_fromSeries_inDate  = df_queryResults.indate #I guess you don't need list, then
list_fromSeries_pnl     = df_queryResults.pnl.tolist() 
list_fromSeries_pnl_Cum = df_queryResults.pnl_cum.tolist() 

fig = go.Figure()
fig.add_trace(
    go.Bar(
        x=list_fromSeries_inDate,
        y=list_fromSeries_pnl,
        showlegend=False,
        marker=dict(color = ['green' if x>0 else 'rgba(219, 10, 91, 1)' for x in list_fromSeries_pnl])
    )
)
fig.add_trace(
    go.Scatter(
        x=list_fromSeries_inDate,
        y=list_fromSeries_pnl_Cum,
        showlegend=False,
        marker=dict(color='MediumPurple')
    )
)
title = this_sn_stratToUse + ", " + str(this_tp) + ", " + str(this_sl) + " ," + this_vc_coin 
fig.update_layout(title=title, height=350)
fig.show()
