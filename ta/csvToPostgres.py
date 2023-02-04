# from SO 21018256
# moved inside template
# should be include?
# use interpreter: D:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe
import pandas as pd
import config_ta
# from sqlalchemy import create_engine
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'

# sql = "DROP TABLE tb_allParamsStats"
# dropResult = connection_SQLAlchemy.execute(sql).fetchall()
# quit()

# engine = create_engine('postgresql://username:password@localhost:5432/mydatabase')
engine = connection_SQLAlchemy
filenameOhneExt = "allParamsStats" #||||||||||||||||||||
fullPath = "D:/_/gitRepos/phoenixRisen/ta/f_write/" + filenameOhneExt + ".csv"
tableName = "tb_" + filenameOhneExt
df=pd.read_csv(fullPath)
df.to_sql(tableName, engine, if_exists='replace')