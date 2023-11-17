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
    # the building blocks for the individual strats ============================
    # aroon (see scratch_aroon.py)------------------------------------------1of3
    AROON_indic_tl  = vbt.IndicatorFactory.from_talib('AROON')
    AROON_indic_pa = vbt.IndicatorFactory.from_pandas_ta('AROON')
    AROON_indic_ta = vbt.IndicatorFactory.from_ta('AroonIndicator')
    aroon_indicResults_tl = AROON_indic_tl.run(
                    high=df_ohlcv_high10m,
                    low=df_ohlcv_low10m,
                    timeperiod=14)
    aroon_indicResults_pa = AROON_indic_pa.run(
                    high=df_ohlcv_high10m,
                    low=df_ohlcv_low10m,
                    length=14)
    aroon_indicResults_ta = AROON_indic_ta.run(
                    close=df_ohlcv_close10m,
                    window=14)
    df_aroonManual = pd.DataFrame()
    n = 14
    df_aroonManual['aroonUp_high' ] = 100 * df_ohlcv_high10m.rolling(n + 1).apply(lambda x: x.argmax()) / n
    df_aroonManual['aroonUp_close'] = 100 * df_ohlcv_close10m.rolling(n + 1).apply(lambda x: x.argmax()) / n


    aroonUp_tl   = aroon_indicResults_tl.aroonup
    aroonUp_pa   = aroon_indicResults_pa.aroonu
    aroonUp_ta   = aroon_indicResults_ta.aroon_up
    aroonUp_high = df_aroonManual.aroonUp_high
    aroonUp_close= df_aroonManual.aroonUp_close
    aroonDown_tl = aroon_indicResults_tl.aroondown
    aroonDown_pa = aroon_indicResults_pa.aroond
    aroonDown_ta = aroon_indicResults_ta.aroon_down
    aroonOsc_pa  = aroon_indicResults_pa.aroonosc
    aroonOsc_ta  = aroon_indicResults_ta.aroon_indicator
    high         = df_ohlcv_high10m
    low          = df_ohlcv_low10m
    df_high_low_df_np = pd.concat([aroonUp_tl  ,
                                    aroonUp_high,
                                    # aroonUp_pa  ,
                                    aroonUp_ta  ,
                                    aroonUp_close,
                                    # aroonDown_pa,
                                    # aroonDown_ta,
                                    # aroonOsc_pa ,
                                    # aroonOsc_ta ,
                                    # high        ,
                                    # low         
                                    ], axis=1)
    # because concat fucks up the index:
    df_high_low_df_np.index = pd.to_datetime(df_high_low_df_np.index, errors='coerce') # check out why later
    df_high_low_df_np.columns =[
                                'aroonUp_tl  ',
                                'aroonUp_high' , 
                                # 'aroonUp_pa  ',
                                'aroonUp_ta  ',
                                'aroonUp_close',
                                # 'aroonDown_tl',
                                # 'aroonDown_pa',
                                # 'aroonDown_ta',
                                # 'aroonOsc_pa ',
                                # 'aroonOsc_ta ',
                                # 'high        ',
                                # 'low         '
                                    ]
    return df_high_low_df_np[(df_high_low_df_np.index >= '2023-09-23 12:10:00')].iloc[0:1000]  
    # return df_high_low_df_np[(df_high_low_df_np.in_spacetime > '2023-09-26 12:30:00')].iloc[0:100]  
    # return df_high_low_df_np.iloc[0:1000]  
    # return df_high_low_df_np.query('index >= "2022-07-02"')
    # # for debug
    # return aroonDown.tail(10)
    # df_two = pd.DataFrame(aroonDown, index=df_ohlcv_close10m.index)
    # # crossover/crossuder --------------------------------------------------2of3
    # cross5over200  = ema005_df.vbt.crossed_above(ema200_df)#.to_numpy()
    # cross5under200 = ema005_df.vbt.crossed_below(ema200_df)#.to_numpy()
    # # # for debug
    # # return cross5over200.head(500)
    # # ma orders ------------------------------------------------------------3of3
    # maOrder_200_150_100 = ((ema200_np > ema150_np) & (ema150_np > ema100_np))
    # maOrder_100_150_200 = ((ema100_np > ema150_np) & (ema150_np > ema200_np))
    # # # debug to see the np with timestamps
    # # df_two = pd.DataFrame(maOrder_100_150_200, index=df_ohlcv_close10m.index)
    # # return df_two.tail(200)
    # # the strats ===============================================================
    # revs_long  = (cross5over200  & maOrder_200_150_100 & (aroonUp   > 90)) # parenthesis around inequality required)
    # revs_short = (cross5under200 & maOrder_100_150_200 & (aroonDown > 90))
    # cont_long  = (cross5over200  & maOrder_100_150_200 & (aroonUp   > 90))
    # cont_short = (cross5under200 & maOrder_200_150_100 & (aroonDown > 90))
    # # df_two = pd.DataFrame(revs_short, index=df_ohlcv_close10m.index)
    # return aroonDown[(df_two.index > '2023-09-26 04:30:00')].iloc[0:1000]  


# for debug
print(':::\n', fn_aroon(df_ohlcv_close10m, 'revs_long', 10, 2))
print("timeStart", timeStart)
print("time__End", datetime.datetime.utcnow())

