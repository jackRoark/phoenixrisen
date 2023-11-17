''' from vbt_sushi-trioUSDT.py and vbt_multiTfMacdStochRsi.py and others from the past
this is the vbt version of ma_200_150_100_55_21.pine

set venv like this D:\_\gitRepos\phoenixRisen>ta\venv_vectorbt\Scripts\activate
run like this (cd to ta): 
    (venv_vectorbt) D:\_\gitRepos\phoenixRisen\ta>d:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe d:/_/gitRepos/phoenixRisen/ta/vbt_sushi-trioUSDT.py
    and with the interpreter set as the one in venv_vectorbt\Scripts as well (d:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe)
'''
import vectorbt as vbt
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 1002)
pd.set_option('display.width', 1003)
pd.set_option('display.max_colwidth', 150)
import numpy as np
import datetime, time
import talib 
import config_ta
from numba import njit, jit
timeStart = datetime.datetime.utcnow()
print("start", timeStart, flush=True)
# ohlcv data -1-1-1-1-1-1-1-1-1-1-1-1-1-1 coins *and* kline -1-1-1-1-1-1-1-1-1-1-1-1 -1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-
# f = open("SELECT.pgsql")                
# f = open("SELECT_singleCoin.pgsql")     
# f = open("SELECT_secondaryCoins.pgsql") 
f = open("SELECT_topCoinsUSDT.pgsql")         
psSql_select = f.read()
f.close()
sql                   = psSql_select
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
df_ohlcv  = pd.read_sql_query(sql, connection_SQLAlchemy, index_col='in_spacetime')#, parse_dates='ms'
df_ohlcv.index = pd.to_datetime(df_ohlcv.index, unit='s')
# ohlcv 10m 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
df_ohlcv_close10m = df_ohlcv.copy()\
                .groupby('vc_symbol')['dp_close']\
                .resample('10min')\
                .last()\
                .unstack()\
                .T 
df_ohlcv_high10m = df_ohlcv.copy()\
                .groupby('vc_symbol')['dp_high']\
                .resample('10min')\
                .max()\
                .unstack()\
                .T 
df_ohlcv_low10m = df_ohlcv.copy()\
                .groupby('vc_symbol')['dp_low']\
                .resample('10min')\
                .min()\
                .unstack()\
                .T 
# the function 111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
def fn_aroon(close, stratToUse, atrMultiplierTP, atrMultiplierSL):    
    # atr ======================================================================
    ATR_indic = vbt.IndicatorFactory.from_talib('ATR')
    atr_indicResults = ATR_indic.run(
                    high=df_ohlcv_high10m,
                    low=df_ohlcv_low10m,
                    close=df_ohlcv_close10m,
                    timeperiod=14)
    atr = atr_indicResults.real
    bandUpperTP = (close + atr * atrMultiplierTP).to_numpy()
    bandLowerTP = (close - atr * atrMultiplierTP).to_numpy() 
    bandUpperSL = (close + atr * atrMultiplierSL).to_numpy()
    bandLowerSL = (close - atr * atrMultiplierSL).to_numpy() 
    # replace nans mit zeros (used in exits)
    bandUpper_ohneNaNsTP = np.nan_to_num(bandUpperTP)   
    bandLower_ohneNaNsTP = np.nan_to_num(bandLowerTP)  
    bandUpper_ohneNaNsSL = np.nan_to_num(bandUpperSL)   
    bandLower_ohneNaNsSL = np.nan_to_num(bandLowerSL)   
    # MAs ======================================================================
    # dfs used for crossovers (vbt fns)
    ema005_df = vbt.MA.run(df_ohlcv_close10m,   5, ewm=True).ma
    ema100_df = vbt.MA.run(df_ohlcv_close10m, 100, ewm=True).ma
    ema150_df = vbt.MA.run(df_ohlcv_close10m, 150, ewm=True).ma
    ema200_df = vbt.MA.run(df_ohlcv_close10m, 200, ewm=True).ma
    # nps used for ma orders (comparisons)
    ema005_np = ema005_df.to_numpy() 
    ema100_np = ema100_df.to_numpy() 
    ema150_np = ema150_df.to_numpy() 
    ema200_np = ema200_df.to_numpy() 
    # the building blocks for the individual strats =====================3 total
    # aroon (see scratch_aroon.py, onenote:aroon, git)----------------------1of3
    AROON_indic_tl  = vbt.IndicatorFactory.from_talib('AROON')
    AROON_indic_ta = vbt.IndicatorFactory.from_ta('AroonIndicator')
    aroon_indicResults_tl = AROON_indic_tl.run(
                    high=df_ohlcv_high10m,
                    low=df_ohlcv_low10m,
                    timeperiod=14)
    aroon_indicResults_ta = AROON_indic_ta.run(
                    close=df_ohlcv_close10m,
                    window=14)
    aroonUp_tl   = aroon_indicResults_tl.aroonup
    aroonDown_tl = aroon_indicResults_tl.aroondown
    aroonUp_ta   = aroon_indicResults_ta.aroon_up
    aroonDown_ta = aroon_indicResults_ta.aroon_down
    # crossover/crossuder --------------------------------------------------2of3
    cross5over200  = ema005_df.vbt.crossed_above(ema200_df).to_numpy()
    cross5under200 = ema005_df.vbt.crossed_below(ema200_df).to_numpy()
    # # for debug
    # return cross5over200.head(500)
    # ma orders ------------------------------------------------------------3of3
    maOrder_200_150_100 = ((ema200_np > ema150_np) & (ema150_np > ema100_np))
    maOrder_100_150_200 = ((ema100_np > ema150_np) & (ema150_np > ema200_np))
    ## debug to see the np with timestamps
    #df_200 = pd.DataFrame(maOrder_200_150_100, index=df_ohlcv_high10m.index, columns=['asdf']) #convert to df one at a time
    #df_100 = pd.DataFrame(maOrder_100_150_200, index=df_ohlcv_high10m.index, columns=['qwer'])
    #df_two = pd.concat([df_200, df_100], axis=1) # x-axix (side by side, instead of both in one column)
    # return df_two
    # the strats ===============================================================
    revs_long  = (cross5over200  & maOrder_200_150_100 & (aroonUp_tl   > 90) & (aroonUp_ta   > 90)) # parenthesis around inequality required)
    revs_short = (cross5under200 & maOrder_100_150_200 & (aroonDown_tl > 90) & (aroonDown_ta > 90))
    cont_long  = (cross5over200  & maOrder_100_150_200 & (aroonUp_tl   > 90) & (aroonUp_ta   > 90))
    cont_short = (cross5under200 & maOrder_200_150_100 & (aroonDown_tl > 90) & (aroonDown_ta > 90))
    df_two = pd.DataFrame(revs_long, index=df_ohlcv_close10m.index)
    # df_revs_long  = pd.DataFrame(revs_long , index=df_ohlcv_low10m.index, columns=['revs_long '])
    # df_revs_short = pd.DataFrame(revs_short, index=df_ohlcv_low10m.index, columns=['revs_short'])
    # df_cont_long  = pd.DataFrame(cont_long , index=df_ohlcv_low10m.index, columns=['cont_long '])
    # df_cont_short = pd.DataFrame(cont_short, index=df_ohlcv_low10m.index, columns=['cont_short'])
    # above weren't needed becuase they're already dfs
    df_four = pd.concat([   revs_long, 
                            revs_short,
                            cont_long ,
                            cont_short], axis=1)
    return df_four.iloc[:1000]


# for debug
print(':::\n', fn_aroon(df_ohlcv_close10m, 'revs_long', 10, 2))
print("timeStart", timeStart)
print("time__End", datetime.datetime.utcnow())

