import pandas as pd
from sqlalchemy import create_engine
import config_ta
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'

# engine = create_engine('postgresql://username:password@localhost:5432/mydatabase')
engine = connection_SQLAlchemy
df=pd.read_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/allParamStats.csv')
df.to_sql('tb_allParamsStats', engine)