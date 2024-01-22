'''from
vbt_aroonMacd4higherTF.py

set venv like this D:\_\gitRepos\phoenixRisen>ta\venv_vectorbt\Scripts\activate
run like this (cd to ta): 
    (venv_vectorbt) D:\_\gitRepos\phoenixRisen\ta>d:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe d:/_/gitRepos/phoenixRisen/ta/vbt_sushi-trioUSDT.py
    and with the interpreter set as the one in venv_vectorbt\Scripts as well (d:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe)
'''
import vectorbt as vbt
import pandas as pd
pd.set_option('display.max_rows', 10)
pd.set_option('display.max_columns', 10)
pd.set_option('display.width', 10)
pd.set_option('display.max_colwidth', 150)
import numpy as np
import datetime, time
import talib 
import config_ta
from numba import njit, jit
timeStart = datetime.datetime.utcnow()
print("start", timeStart, flush=True)
# ohlcv data -1-1-1-1-1-1-1-1-1-1-1-1-1-1 coins *and* kline -1-1-1-1-1-1-1-1-1-1-1-1 -1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-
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
df_ohlcv_close180m = df_ohlcv.copy()\
                .groupby('vc_symbol')['dp_close']\
                .resample('180min')\
                .last()\
                .unstack()\
                .T 
df_ohlcv_close240m = df_ohlcv.copy()\
                .groupby('vc_symbol')['dp_close']\
                .resample('240min')\
                .last()\
                .unstack()\
                .T 
df_ohlcv_close360m = df_ohlcv.copy()\
                .groupby('vc_symbol')['dp_close']\
                .resample('360min')\
                .last()\
                .unstack()\
                .T 
df_ohlcv_close480m = df_ohlcv.copy()\
                .groupby('vc_symbol')['dp_close']\
                .resample('480min')\
                .last()\
                .unstack()\
                .T 
df_ohlcv_close1440m = df_ohlcv.copy()\
                .groupby('vc_symbol')['dp_close']\
                .resample('1440min')\
                .last()\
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
    # the building blocks for the individual strats =====================6 total
    # aroon (see scratch_aroon.py, onenote:aroon, git)----------------------1of6
    AROON_indic_tl  = vbt.IndicatorFactory.from_talib('AROON')
    AROON_indic_ta = vbt.IndicatorFactory.from_ta('AroonIndicator')
    aroon_indicResults_tl = AROON_indic_tl.run(
                    high=df_ohlcv_high10m,
                    low=df_ohlcv_low10m,
                    timeperiod=14)
    aroon_indicResults_ta = AROON_indic_ta.run(
                    close=df_ohlcv_close10m,
                    window=14)
    aroonUp_tl   = aroon_indicResults_tl.aroonup.to_numpy()
    aroonDown_tl = aroon_indicResults_tl.aroondown.to_numpy()
    aroonUp_ta   = aroon_indicResults_ta.aroon_up.to_numpy()
    aroonDown_ta = aroon_indicResults_ta.aroon_down.to_numpy()
    # crossover/crossuder --------------------------------------------------2of6
    cross5over200  = ema005_df.vbt.crossed_above(ema200_df).to_numpy()
    cross5under200 = ema005_df.vbt.crossed_below(ema200_df).to_numpy()
    # ma 'orders' ----------------------------------------------------------3of6  --->soon DEP?
    maOrder_200_150_100 = ((ema200_np > ema150_np) & (ema150_np > ema100_np))
    maOrder_100_150_200 = ((ema100_np > ema150_np) & (ema150_np > ema200_np))
    # macd higher TF 180 min -----------------------------------------------4of6
    # BASE
    macdBASE_indResults = vbt.MACD.run(
                    close=df_ohlcv_close180m,
                    fast_window=12,
                    slow_window=26,
                    signal_window=9,
                    macd_ewm=True,
                    signal_ewm=True,
                    short_name='sn_macd180',
                    hide_params=None,
                    hide_default=True)
    # 180 only
    MACD_180_macd = macdBASE_indResults.macd
    MACD_180_sgnl = macdBASE_indResults.signal
    MACD_180_hist = MACD_180_macd - MACD_180_sgnl
    # the calculations are for up to xx:59, so xx:00 has just started and hasn't 
    # closed yet, so use previous group.
    MACD_180_his1 = MACD_180_hist.shift(1)
    # 180 aligned with 10; shift it back first, then align
    MACD_180_10_his2, _ = MACD_180_his1.align(df_ohlcv_close10m, broadcast_axis=0, method='ffill', join='outer')
    # then compare to 180 min ago
    MACD_180_10_hisShift = MACD_180_10_his2.shift(18)
    MACD_180_10_hisDelta = MACD_180_10_his2 - MACD_180_10_hisShift
    MACD_180_10_hisDelta_np = MACD_180_10_hisDelta.to_numpy()
    # macd higher TF 240 min -----------------------------------------------5of6
    macdBASE_indResults = vbt.MACD.run(
                    close=df_ohlcv_close240m,
                    fast_window=12,
                    slow_window=26,
                    signal_window=9,
                    macd_ewm=True,
                    signal_ewm=True,
                    short_name='sn_macd240',
                    hide_params=None,
                    hide_default=True)
    MACD_240_macd = macdBASE_indResults.macd
    MACD_240_sgnl = macdBASE_indResults.signal
    MACD_240_hist = MACD_240_macd - MACD_240_sgnl
    MACD_240_his1 = MACD_240_hist.shift(1)
    MACD_240_10_his2, _ = MACD_240_his1.align(df_ohlcv_close10m, broadcast_axis=0, method='ffill', join='outer')
    MACD_240_10_hisShift = MACD_240_10_his2.shift(24)
    MACD_240_10_hisDelta = MACD_240_10_his2 - MACD_240_10_hisShift
    MACD_240_10_hisDelta_np = MACD_240_10_hisDelta.to_numpy()
    # # macd higher TF 360 min ---------------------------------------------6of6
    macdBASE_indResults = vbt.MACD.run(
                    close=df_ohlcv_close360m,
                    fast_window=12,
                    slow_window=26,
                    signal_window=9,
                    macd_ewm=True,
                    signal_ewm=True,
                    short_name='sn_macd360',
                    hide_params=None,
                    hide_default=True)
    MACD_360_macd = macdBASE_indResults.macd
    MACD_360_sgnl = macdBASE_indResults.signal
    MACD_360_hist = MACD_360_macd - MACD_360_sgnl
    MACD_360_his1 = MACD_360_hist.shift(1)
    MACD_360_10_his2, _ = MACD_360_his1.align(df_ohlcv_close10m, broadcast_axis=0, method='ffill', join='outer')
    MACD_360_10_hisShift = MACD_360_10_his2.shift(36)
    MACD_360_10_hisDelta = MACD_360_10_his2 - MACD_360_10_hisShift
    MACD_360_10_hisDelta_np = MACD_360_10_hisDelta.to_numpy()
    # # macd higher TF 480 min ---------------------------------------------7of6
    macdBASE_indResults = vbt.MACD.run(
                    close=df_ohlcv_close480m,
                    fast_window=12,
                    slow_window=26,
                    signal_window=9,
                    macd_ewm=True,
                    signal_ewm=True,
                    short_name='sn_macd480',
                    hide_params=None,
                    hide_default=True)
    MACD_480_macd = macdBASE_indResults.macd
    MACD_480_sgnl = macdBASE_indResults.signal
    MACD_480_hist = MACD_480_macd - MACD_480_sgnl
    MACD_480_his1 = MACD_480_hist.shift(1)
    MACD_480_10_his2, _ = MACD_480_his1.align(df_ohlcv_close10m, broadcast_axis=0, method='ffill', join='outer')
    MACD_480_10_hisShift = MACD_480_10_his2.shift(48)
    MACD_480_10_hisDelta = MACD_480_10_his2 - MACD_480_10_hisShift
    MACD_480_10_hisDelta_np = MACD_480_10_hisDelta.to_numpy()
    # # macd higher TF 1440 mih --------------------------------------------8of6
    macdBASE_indResults = vbt.MACD.run(
                    close=df_ohlcv_close1440m,
                    fast_window=12,
                    slow_window=26,
                    signal_window=9,
                    macd_ewm=True,
                    signal_ewm=True,
                    short_name='sn_macd1440',
                    hide_params=None,
                    hide_default=True)
    MACD_1440_macd = macdBASE_indResults.macd
    MACD_1440_sgnl = macdBASE_indResults.signal
    MACD_1440_hist = MACD_1440_macd - MACD_1440_sgnl
    MACD_1440_his1 = MACD_1440_hist.shift(1)
    MACD_1440_10_his2, _ = MACD_1440_his1.align(df_ohlcv_close10m, broadcast_axis=0, method='ffill', join='outer')
    MACD_1440_10_hisShift = MACD_1440_10_his2.shift(114)
    MACD_1440_10_hisDelta = MACD_1440_10_his2 - MACD_1440_10_hisShift
    MACD_1440_10_hisDelta_np = MACD_1440_10_hisDelta.to_numpy()

    # the strats ===============================================================
    # longs --------------------------------------------------------------------
    # first: 1 each of the 5
    m_180_long  = (cross5over200
                    & (MACD_180_10_hisDelta_np > 0))
    m_240_long  = (cross5over200
                    & (MACD_240_10_hisDelta_np > 0))
    m_360_long  = (cross5over200
                    & (MACD_360_10_hisDelta_np > 0))
    m_480_long  = (cross5over200
                    & (MACD_480_10_hisDelta_np > 0))
    m_1440_long = (cross5over200
                    & (MACD_1440_10_hisDelta_np > 0))
    # next: first 2, first 3
    m_180_240_long = (cross5over200
                    & (MACD_180_10_hisDelta_np > 0)
                    & (MACD_240_10_hisDelta_np > 0))
    m_180_240_360_long = (cross5over200
                    & (MACD_180_10_hisDelta_np > 0)
                    & (MACD_240_10_hisDelta_np > 0)
                    & (MACD_360_10_hisDelta_np > 0))
    # lastly: last 2
    m_480_1440_long = (cross5over200
                    & (MACD_480_10_hisDelta_np > 0)
                    & (MACD_1440_10_hisDelta_np > 0))
    # shorts -------------------------------------------------------------------
    m_180_short  = (cross5under200
                    & (MACD_180_10_hisDelta_np < 0))
    m_240_short  = (cross5under200
                    & (MACD_240_10_hisDelta_np < 0))
    m_360_short  = (cross5under200
                    & (MACD_360_10_hisDelta_np < 0))
    m_480_short  = (cross5under200
                    & (MACD_480_10_hisDelta_np < 0))
    m_1440_short = (cross5under200
                    & (MACD_1440_10_hisDelta_np < 0))
    m_180_240_short = (cross5under200
                    & (MACD_180_10_hisDelta_np < 0)
                    & (MACD_240_10_hisDelta_np < 0))
    m_180_240_360_short = (cross5under200
                    & (MACD_180_10_hisDelta_np < 0)
                    & (MACD_240_10_hisDelta_np < 0)
                    & (MACD_360_10_hisDelta_np < 0))
    m_480_1440_short = (cross5under200
                    & (MACD_480_10_hisDelta_np < 0)
                    & (MACD_1440_10_hisDelta_np < 0))

    # to determine sides =======================================================
    # if strat x, along with its side, is passed in, assign it its boolean of 
    # whether it triggered or not; also assign the other side a false (brilly)
    # longs:--------------------------------------------------------------------
    if stratToUse == 'm_180_long': 
       thisStrat_bull = m_180_long
       thisStrat_bear = False
    if stratToUse == 'm_240_long': 
       thisStrat_bull = m_240_long
       thisStrat_bear = False
    if stratToUse == 'm_360_long': 
       thisStrat_bull = m_360_long
       thisStrat_bear = False
    if stratToUse == 'm_480_long': 
       thisStrat_bull = m_480_long
       thisStrat_bear = False
    if stratToUse == 'm_1440_long': 
       thisStrat_bull = m_1440_long
       thisStrat_bear = False

    if stratToUse == 'm_180_240_long': 
       thisStrat_bull = m_180_240_long
       thisStrat_bear = False
    if stratToUse == 'm_180_240_360_long': 
       thisStrat_bull = m_180_240_360_long
       thisStrat_bear = False
    if stratToUse == 'm_480_1440_long': 
       thisStrat_bull = m_480_1440_long
       thisStrat_bear = False
    # shorts:-------------------------------------------------------------------
    if stratToUse == 'm_180_short': 
       thisStrat_bear = m_180_short
       thisStrat_bull = False
    if stratToUse == 'm_240_short': 
       thisStrat_bear = m_240_short
       thisStrat_bull = False
    if stratToUse == 'm_360_short': 
       thisStrat_bear = m_360_short
       thisStrat_bull = False
    if stratToUse == 'm_480_short': 
       thisStrat_bear = m_480_short
       thisStrat_bull = False
    if stratToUse == 'm_1440_short': 
       thisStrat_bear = m_1440_short
       thisStrat_bull = False

    if stratToUse == 'm_180_240_short': 
       thisStrat_bear = m_180_240_short
       thisStrat_bull = False
    if stratToUse == 'm_180_240_360_short': 
       thisStrat_bear = m_180_240_360_short
       thisStrat_bull = False
    if stratToUse == 'm_480_1440_short': 
       thisStrat_bear = m_480_1440_short
       thisStrat_bull = False

    # for entries===============================================================
    side = np.where(thisStrat_bull,  1, 0   )
    side = np.where(thisStrat_bear, -1, side)
    # for exits=================================================================
    tp   = np.where(thisStrat_bull, bandUpper_ohneNaNsTP, 0 ) # if bull, tp is up   (if no bull, no order (for now))
    tp   = np.where(thisStrat_bear, bandLower_ohneNaNsTP, tp) # if bear, tp is down (if no bear, then either bull or nothing--get what bull said above)
    sl   = np.where(thisStrat_bull, bandLower_ohneNaNsSL, 0 ) # if bull, sl is down (if no bull, no order for now (check bear below))
    sl   = np.where(thisStrat_bear, bandUpper_ohneNaNsSL, sl) # if bear, sl is up   (if no bear, then leave what above said (bull or nothing))
    # they get spit out as dfs again
    return side, tp, sl

# IndicatorFactory (what to pass into the fn; and what to get back)22222222222222222222222222222222222222222222222222222
ind_aroon = vbt.IndicatorFactory(
        class_name="cn_aroon",
        short_name="sn",
        input_names=["close"],#I'm not passing in the other 3 price arrays-->you should
        param_names=['stratToUse', 'atrMultiplierTP', 'atrMultiplierSL'],
        output_names=["side", "tp", "sl"]
).from_apply_func(
        fn_aroon, 
        # defaults------------------------:
        stratToUse       = 'm_180_long', 
        atrMultiplierTP = 10,
        atrMultiplierSL = 1.5)
# run indicator passing params, get results for entries/exits 3333333333333333333333333333333333333333333333333333333333
results = ind_aroon.run(
        close = df_ohlcv_close10m, 
        # force defaults by commenting below-------
        stratToUse = ['m_180_long',
                        'm_240_long',
                        'm_360_long',
                        'm_480_long',
                        'm_1440_long',
                        'm_180_240_long',
                        'm_180_240_360_long',
                        'm_480_1440_long',
                        'm_180_short',
                        'm_240_short',
                        'm_360_short',
                        'm_480_short',
                        'm_1440_short',
                        'm_180_240_short',
                        'm_180_240_360_short',
                        'm_480_1440_short'],
        atrMultiplierTP = [5, 10],
        atrMultiplierSL = [1.5],
        param_product=True)

# create entries/exits for portfolio 44444444444444444444444444444444444444444444444444444444444444444444444444444444444
df_entries       = results.side ==  1
df_short_entries = results.side == -1
df_tp            = results.tp
df_sl            = results.sl

np_entries       =       df_entries.to_numpy()
np_short_entries = df_short_entries.to_numpy()
np_tp            =            df_tp.to_numpy()
np_sl            =            df_sl.to_numpy()

np_ohlc_close5m = df_ohlcv_close10m.to_numpy()
np_ohlc_high5m  = df_ohlcv_high10m.to_numpy()
np_ohlc_low5m   = df_ohlcv_low10m.to_numpy()

@njit
def adjust_sl_func_nb(c, *adjust_sl_args):
    sl_stopPrice_orig = np_sl[c.init_i, c.col]
    close_now         = c.curr_price
    sl_stopPercent_new = abs((sl_stopPrice_orig - close_now)      /close_now)
    sl_stop            = sl_stopPercent_new
    if 1 == 1:
        return sl_stop, False
    return c.curr_stop, c.curr_trail
@njit
def adjust_tp_func_nb(c, *adjust_tp_args):                  
    tp_stopPrice_orig  = np_tp[c.init_i, c.col]               
    close_now         = c.init_price
    tp_stopPercent_new = abs((tp_stopPrice_orig - close_now)/close_now)
    tp_stop            = tp_stopPercent_new

    ### print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")
    if 2 == 2:
        return tp_stop
    return c.curr_stop

# portfolio takes in entries/exits 5555555555555555555555555555555555555555555555555555555555555555555555555555555555555
pf = vbt.Portfolio.from_signals(
        close         = df_ohlcv_close10m, 
        entries       = df_entries, 
        exits         = False,
        short_entries = df_short_entries, 
        short_exits   = False,
        upon_opposite_entry='Ignore',
        adjust_sl_func_nb=adjust_sl_func_nb,
        adjust_sl_args=(np_ohlc_high5m, np_ohlc_low5m, np_sl),
        adjust_tp_func_nb=adjust_tp_func_nb,
        adjust_tp_args=(np_ohlc_high5m, np_ohlc_low5m, np_tp)
        ) 


# lists: entry/exits/trades/positions/orders (closedPNL)========================
# dfs of trades/orders/allParamsStats
df_tradesListALL = pf.entry_trades.records_readable
df_allParamsStats = pf.stats(agg_func=None)
# csvs of trades/orders/allParamsStats
df_tradesListALL.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/tradesALL.csv')
df_allParamsStats.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/allParamsStats.csv')


print("timeStart", timeStart)
print("time__End", datetime.datetime.utcnow())

# csv to sql table (from csvToPostgres.py)======================================
from sqlalchemy import create_engine
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine                = connection_SQLAlchemy
# tableNameOhnePrefix   = "230715_230903_aroon"       # large |||||||||||||||||||
# tableNameOhnePrefix   = "230725_230913_aroon"       # large |||||||||||||||||||
# tableNameOhnePrefix   = "230804_230923_aroon"       # large |||||||||||||||||||
# tableNameOhnePrefix   = "230814_231003_aroon"
# tableNameOhnePrefix   = "230824_231013_aroon"
# tableNameOhnePrefix   = "230903_231023_aroon"
# tableNameOhnePrefix   = "230913_231102_aroonHTs"
# tableNameOhnePrefix   = "230715_230903_aroonHTs"
# tableNameOhnePrefix   = "230715_230903_aroonHTs"
# tableNameOhnePrefix   = "230923_231112_aroonHTs"
# tableNameOhnePrefix   = "231003_231122_aroonHTs"
# tableNameOhnePrefix   = "230725_230913_aroonHTs"
# tableNameOhnePrefix   = "230903_231023_aroonHTs"
# tableNameOhnePrefix   = "231023_231212_aroonHTs"
# tableNameOhnePrefix   = "231102_231219_aroonHTs_v2"
# tableNameOhnePrefix   = "231202_240119_aroonHTs_v2"
tableNameOhnePrefix   = "231202_240121_aroonHTs_v2"


# tableNameOhnePrefix   = "230824_230913_aroon_right" # small |||||||||||||||||||
# tableNameOhnePrefix   = "230903_230923_aroon_right" # small |||||||||||||||||||
# tableNameOhnePrefix   = "230913_231003_aroon_right" # small |||||||||||||||||||
filenameOhneExt_ta  = "tradesALL"
fullPath_ta         = "D:/_/gitRepos/phoenixRisen/ta/f_write/" + filenameOhneExt_ta + ".csv"
tableName_ta        = "tb_ta_" + tableNameOhnePrefix
df=pd.read_csv(fullPath_ta)
df.to_sql(tableName_ta, engine, if_exists='replace')

filenameOhneExt_aps = "allParamsStats"
fullPath_aps        = "D:/_/gitRepos/phoenixRisen/ta/f_write/" + filenameOhneExt_aps + ".csv"
tableName_aps       = "tb_aps_" + tableNameOhnePrefix
df=pd.read_csv(fullPath_aps)
df.to_sql(tableName_aps, engine, if_exists='replace')

print(f'''created tables {tableName_ta} and {tableName_aps} at {datetime.datetime.utcnow()}
            CREATE INDEX now...
            
            CREATE INDEX 
                ix_column_pnl_entryTimestamp__524right 
            ON 
                tb_ta_230301_230524_usdt_right ( 
                    "Column", 
                    "PnL", 
                    "Entry Timestamp" ASC )
        open vbt_resultsAnalysis\dashboards\scratch_createIndex.pgsql in phoenixRisen_pqSQL.code-workspace
        ''')
