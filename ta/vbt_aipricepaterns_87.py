#  87-How to use combinations in vectorbt---------------------------------------
import pandas as pd
# pd.set_option('display.max_rows', 300)
import numpy as np
import vectorbt as vbt
import pandas_ta as ta
import config_ta
#region: data
f = open("ta/SELECT.pgsql")
psSql_select = f.read()
f.close()
DB_HOST = '127.0.0.1'  
DB_NAME = 'postgres'  
DB_USER = 'postgres'      
DB_PASS = 'p7432ttP'      
DB_PORT = '5432'      
sql                   = psSql_select
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
df_ohlcv  = pd.read_sql_query(sql, connection_SQLAlchemy, index_col='in_spacetime')#, parse_dates='ms'
df_ohlcv.index = pd.to_datetime(df_ohlcv.index, unit='ms')
#endregion
# MY data-----------------------------------------------------------------------
data = df_ohlcv.copy().\
            groupby('vc_coin')['dp_close']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 
# HIS data----------------------------------------------------------------------
# dataset = pd.read_csv('ta/dataset_5m_180day_tickers.csv' , index_col=0)
# dataset.index = pd.to_datetime(dataset.index)
# data = dataset.copy().\
#     groupby('symbol')['close']\
#     .resample('30Min')\
#     .last()\
#     .unstack()\
#     .T

# print(data.head())
# print(data.tail())
print(data)
quit()

grid = np.arange(10,250, 10)
# print(grid)
# quit()
fast, slow = vbt.MA.run_combs(
    data, 
    window=grid,
    r=2,
    short_names=['fa', 'lo']
)
entries = fast.ma_crossed_above(slow)
exits   = fast.ma_crossed_below(slow)

pf = vbt.Portfolio.from_signals(data, entries, exits, fees=0.001, init_cash=20000)
comb = pf.total_return().unstack('vc_coin')
# print(comb)
max_return = pf.total_return().groupby('vc_coin').max()
print(max_return)
max_vals = pf.total_return().groupby('vc_coin').idxmax()
print(max_vals)
winrates = pf.trades.win_rate().groupby('vc_coin').max()
print(winrates)
winrates.vbt.barplot(xaxis_title='vc_coin', yaxis_title='Max total return', height=400, width=1200).show()

# grid:
# ...
# 200       210         -0.324177   -0.370738 -0.328642 -0.537090 -0.516794 -0.383652 -0.544742 -0.387559 -0.338950  ... -0.340343 -0.598933 -0.500981 -0.215610 -0.568496 -0.516081 -0.406812 -0.596244 -0.518388        
#           220         -0.308727   -0.102292 -0.222701 -0.449722 -0.419952 -0.460194 -0.328553 -0.428611 -0.385241  ... -0.167071 -0.580084 -0.364334  0.187863 -0.509801 -0.440947 -0.375500 -0.568401 -0.456527        
#           230         -0.320508   -0.060516 -0.313429 -0.490539 -0.372664 -0.334601 -0.548379 -0.439911 -0.429382  ... -0.208959 -0.565260 -0.353859  0.052246 -0.221975 -0.320407 -0.417227 -0.458280 -0.459780        
#           240         -0.317881   -0.051149 -0.279759 -0.484181 -0.393752 -0.561675 -0.582741 -0.253952 -0.391218  ... -0.237222 -0.534041 -0.322504 -0.036751 -0.183104 -0.320205 -0.334991 -0.437776 -0.361298        
# 210       220         -0.514148   -0.299400 -0.482782 -0.617116 -0.480816 -0.489451 -0.558607 -0.536678 -0.536759  ... -0.278459 -0.620535 -0.496245 -0.024442 -0.526471 -0.510769 -0.511090 -0.612849 -0.483402        
#           230         -0.411992   -0.224996 -0.377727 -0.556720 -0.511113 -0.517428 -0.529158 -0.483150 -0.452091  ... -0.244804 -0.607227 -0.311947 -0.055221 -0.348869 -0.456921 -0.429613 -0.338053 -0.393297        
#           240         -0.333098   -0.097633 -0.315354 -0.545811 -0.401165 -0.549296 -0.438037 -0.369555 -0.427327  ... -0.267894 -0.572956 -0.356231 -0.115418 -0.154303 -0.457494 -0.347326 -0.322156 -0.334357        
# 220       230         -0.471005   -0.273113 -0.396241 -0.637136 -0.542457 -0.601547 -0.475136 -0.481426 -0.494154  ... -0.450542 -0.595581 -0.417962 -0.185950 -0.312126 -0.522178 -0.456582 -0.311440 -0.414613        
#           240         -0.387032   -0.145274 -0.359769 -0.543382 -0.442714 -0.652957 -0.404973 -0.389881 -0.524910  ... -0.265000 -0.566396 -0.370957 -0.194872 -0.212284 -0.450710 -0.388652 -0.406922 -0.362735        
# 230       240         -0.402148   -0.250965 -0.346206 -0.594910 -0.520147 -0.688150 -0.371660 -0.560093 -0.640013  ... -0.346440 -0.605597 -0.492846 -0.364510 -0.402824 -0.488495 -0.480773 -0.526230 -0.492964        

# (venv_vectorbt) D:\_\gitRepos\phoenixRisen>d:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe d:/_/gitRepos/phoenixRisen/ta/vbt_aipricepaterns_87.py
# vc_coin
# 1000000NFT   -0.130077
# 100000SHIB    0.136126
# 1000DENT      0.038216
# 1000HOT      -0.177925
# 1000REEF     -0.163607
#                 ...
# YGG           0.070760
# ZEC          -0.090752
# ZEN           0.002351
# ZIL          -0.241716
# ZRX          -0.125884
# Name: total_return, Length: 129, dtype: float64
# vc_coin
# 1000000NFT    (180, 230, 1000000NFT)
# 100000SHIB     (50, 160, 100000SHIB)
# 1000DENT        (120, 230, 1000DENT)
# 1000HOT           (30, 160, 1000HOT)
# 1000REEF        (110, 230, 1000REEF)
#                        ...
# YGG                   (90, 130, YGG)
# ZEC                   (90, 170, ZEC)
# ZEN                   (60, 140, ZEN)
# ZIL                   (80, 220, ZIL)
# ZRX                   (50, 210, ZRX)
# Name: total_return, Length: 129, dtype: object
# vc_coin
# 1000000NFT    0.417722
# 100000SHIB    0.471698
# 1000DENT      0.493151
# 1000HOT       0.452381
# 1000REEF      0.486486
#                 ...
# YGG           0.447368
# ZEC           0.451613
# ZEN           0.459184
# ZIL           0.462810
# ZRX           0.461538
# Name: win_rate, Length: 129, dtype: float64