# from sql_for_buttons.py and buttons_twoColumns.py
#region: header
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ta')
import config_ta
import pandas as pd
from sqlalchemy import create_engine, text
import plotly.graph_objects as go
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine = create_engine(connection_SQLAlchemy)
#endregion


# db calls =====================================================================
def db_tb_aps_ALL():
    sql = """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema='public'
        AND table_name LIKE '%tb_aps%'
        ORDER BY table_name"""
    df_queryResults = pd.read_sql_query(sql=text(sql), con=engine.connect())
    return df_queryResults

print(db_tb_aps_ALL())
print(type(db_tb_aps_ALL()))