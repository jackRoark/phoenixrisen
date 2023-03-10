import pandas as pd
import config_ta
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 150)

f = open("d:/_/gitRepos/phoenixRisen/ta/tb_trades.pgsql") 
psSql_queryFile = f.read()
f.close()
sql                   = psSql_queryFile
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
df_trades  = pd.read_sql_query(sql, connection_SQLAlchemy)#, parse_dates='ms', index_col='in_spacetime'
# df_trades.index = pd.to_datetime(df_trades.index, unit='ms')
# asfd = int(df_trades['in_spacetime'])
# print(asfd)

# for asfd in df_trades:
#     print(df_trades['size'])
# for row in df_trades.itertuples(index=True, name='Pandas'):
#     print(row.c1, row.c2)

    
for i in range(0, len(df_trades)):
    print(df_trades.iloc[i]['size'], df_trades.iloc[i]['pnl'], int(df_trades.iloc[i]['in_spacetime']))

print(
    f"box{int(df_trades['in_spacetime'])}"
     , 
     file=open('D:/_/gitRepos/phoenixRisen/ta/boxFiles/test.txt', 'a')
)
