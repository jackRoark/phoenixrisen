# from SO 21018256
# moved inside template
# should be include?
# use interpreter: D:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe
import pandas as pd
import config_ta
# from sqlalchemy import create_engine
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
# engine = connection_SQLAlchemy


# allParamsStats ===============================================================
filenameOhneExt     = "allParamsStats"         # 1 ||||
fullPath            = "D:/_/gitRepos/phoenixRisen/ta/f_write/" + filenameOhneExt + ".csv"
tableNameOhnePrefix = "test" # 2 |||| use again below
tableName           = "tb_aps_" + tableNameOhnePrefix
df=pd.read_csv(fullPath)
df.to_sql(tableName, connection_SQLAlchemy, if_exists='replace')           


# tradesALL ====================================================================
filenameOhneExt     = "tradesALL" # 3 ||||
fullPath            = "D:/_/gitRepos/phoenixRisen/ta/f_write/" + filenameOhneExt + ".csv"
# tableNameOhnePrefix = "220531_230203_trioOnly"
tableName           = "tb_ta_" + tableNameOhnePrefix
df=pd.read_csv(fullPath)
df.to_sql(tableName, engine, if_exists='replace')