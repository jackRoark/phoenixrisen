'''from
ta\vbt_aroon.py with macd higher timeframes from
ta\vbt_multiTfMacdStochRsi.py
this is the vbt version of ma_200_150_100_55_21.pine, added macds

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
    MACD_180_his1 = MACD_180_macd.shift(1) - MACD_180_sgnl.shift(1)
    MACD_180_hisb = MACD_180_hist.shift(1) # same as above
    print("\nVVVVVVVVvvvvvvvv MACD_180_hist\n", MACD_180_hist.loc['2023-11-02 00:50:00':'2023-11-02 20:50:00'])
    print("\nxxxxxxxxxxxxxxxx MACD_180_his1\n", MACD_180_his1.loc['2023-11-02 00:50:00':'2023-11-02 20:50:00'])
    # 180 aligned with 10; the 3 values (all DFs have to have the same shape)
    MACD_180_10_macd, _ = MACD_180_macd.align(df_ohlcv_close10m, broadcast_axis=0, method='ffill', join='outer')
    MACD_180_10_sgnl, _ = MACD_180_sgnl.align(df_ohlcv_close10m, broadcast_axis=0, method='ffill', join='outer')
    MACD_180_10_hist    = MACD_180_10_macd - MACD_180_10_sgnl
    MACD_180_10_his1    = MACD_180_10_hist.shift(2) # no
    # shift it back first, then align
    MACD_180_10_his2, _ = MACD_180_his1.align(df_ohlcv_close10m, broadcast_axis=0, method='ffill', join='outer')
    # then compare to 180 min ago
    MACD_180_10_hisShift = MACD_180_10_his2.shift(18)
    MACD_180_10_hisDelta = MACD_180_10_his2 - MACD_180_10_hisShift

#region: foo
    # # macd higher TF 240 min -----------------------------------------------5of6
    # # BASE
    # macdBASE_indResults = vbt.MACD.run(
    #                 close=df_ohlcv_close240m,
    #                 fast_window=12,
    #                 slow_window=26,
    #                 signal_window=9,
    #                 macd_ewm=True,
    #                 signal_ewm=True,
    #                 short_name='sn_macd240',
    #                 hide_params=None,
    #                 hide_default=True)
    # # 240 only
    # MACD_240_macd = macdBASE_indResults.macd
    # MACD_240_sgnl = macdBASE_indResults.signal
    # print("\nVVVVVVVVvvvvvvvv MACD_240_macddddd\n", MACD_240_macd.loc['2023-11-02 00:50:00':'2023-11-02 20:50:00'])
    # print("\nxxxxxxxxxxxxxxxx MACD_240_sgnl\n", MACD_240_sgnl.loc['2023-11-02 00:50:00':'2023-11-02 20:50:00'])
    # # 240 aligned with 10; the 3 values
    # MACD_240_10_macd, _ = MACD_240_macd.align(df_ohlcv_close10m, broadcast_axis=0, method='bfill', join='right')  
    # MACD_240_10_sgnl, _ = MACD_240_sgnl.align(df_ohlcv_close10m, broadcast_axis=0, method='bfill', join='right')  
    # MACD_240_10_hist    = MACD_240_10_macd - MACD_240_10_sgnl
    # # macd higher TF 360 min -----------------------------------------------6of6
    # # BASE
    # macdBASE_indResults = vbt.MACD.run(
    #                 close=df_ohlcv_close360m,
    #                 fast_window=12,
    #                 slow_window=26,
    #                 signal_window=9,
    #                 macd_ewm=True,
    #                 signal_ewm=True,
    #                 short_name='sn_macd360',
    #                 hide_params=None,
    #                 hide_default=True)
    # # 360 only
    # MACD_360_macd = macdBASE_indResults.macd
    # MACD_360_sgnl = macdBASE_indResults.signal
    # print("\nVVVVVVVVvvvvvvvv MACD_360_macddddd\n", MACD_360_macd.loc['2023-11-02 00:50:00':'2023-11-02 20:50:00'])
    # print("\nxxxxxxxxxxxxxxxx MACD_360_sgnl\n", MACD_360_sgnl.loc['2023-11-02 00:50:00':'2023-11-02 20:50:00'])
    # # 360 aligned with 10; the 3 values
    # MACD_360_10_macd, _ = MACD_360_macd.align(df_ohlcv_close10m, broadcast_axis=0, method='bfill', join='right')  
    # MACD_360_10_sgnl, _ = MACD_360_sgnl.align(df_ohlcv_close10m, broadcast_axis=0, method='bfill', join='right')  
    # MACD_360_10_hist    = MACD_360_10_macd - MACD_180_10_sgnl
#endregion


    df_four = pd.concat([   MACD_180_hist, 
                            MACD_180_10_his2,
                            MACD_180_10_hisShift,
                            MACD_180_10_hisDelta
                            ], axis=1, keys=[
                            'MACD_180_10_hist', 
                            'MACD_180_10_his2',
                            'MACD_180_10_hisShift',
                            'MACD_180_10_hisDelta'
                            ])
    
    return df_four.loc['2023-11-02 03:00:00':'2023-11-02 18:00:00']


# for debug
print('\n:::::::::::::::: MACD_180_10_his2\n', fn_aroon(df_ohlcv_close10m, 'revs_long', 10, 2))
print("timeStart", timeStart)
print("time__End", datetime.datetime.utcnow())




###   # the strats ===============================================================
###   revs_long  = (cross5over200  & maOrder_200_150_100 & (aroonUp_tl   > 90) & (aroonUp_ta   > 90)) # parenthesis around inequality required)
###   revs_short = (cross5under200 & maOrder_100_150_200 & (aroonDown_tl > 90) & (aroonDown_ta > 90))
###   cont_long  = (cross5over200  & maOrder_100_150_200 & (aroonUp_tl   > 90) & (aroonUp_ta   > 90))
###   cont_short = (cross5under200 & maOrder_200_150_100 & (aroonDown_tl > 90) & (aroonDown_ta > 90))
###      # to determine sides (and opposites?)=======================================
###   # if strat x, along with its side, is passed in, assign it its boolean of 
###   # whether it triggered or not; also assign the other side a false (brilly)
###   if stratToUse == 'revs_long': 
###      thisStrat_bull = revs_long
###      thisStrat_bear = False
###   if stratToUse == 'revs_short': 
###      thisStrat_bull = False
###      thisStrat_bear = revs_short
###   if stratToUse == 'cont_long':
###      thisStrat_bull = cont_long
###      thisStrat_bear = False
###   if stratToUse == 'cont_short':
###      thisStrat_bull = False
###      thisStrat_bear = cont_short
###      # for entries===============================================================
###   side = np.where(thisStrat_bull,  1, 0   )
###   side = np.where(thisStrat_bear, -1, side)
###   # for exits=================================================================
###   tp   = np.where(thisStrat_bull, bandUpper_ohneNaNsTP, 0 ) # if bull, tp is up   (if no bull, no order (for now))
###   tp   = np.where(thisStrat_bear, bandLower_ohneNaNsTP, tp) # if bear, tp is down (if no bear, then either bull or nothing--get what bull said above)
###   sl   = np.where(thisStrat_bull, bandLower_ohneNaNsSL, 0 ) # if bull, sl is down (if no bull, no order for now (check bear below))
###   sl   = np.where(thisStrat_bear, bandUpper_ohneNaNsSL, sl) # if bear, sl is up   (if no bear, then leave what above said (bull or nothing))
###   # they get spit out as dfs again
###   return side, tp, sl
###      dicatorFactory (what to pass into the fn; and what to get back)22222222222222222222222222222222222222222222222222222
###   aroon = vbt.IndicatorFactory(
###       class_name="cn_aroon",
###       short_name="sn",
###       input_names=["close"],#I'm not passing in the other 3 price arrays-->you should
###       param_names=['stratToUse', 'atrMultiplierTP', 'atrMultiplierSL'],
###       output_names=["side", "tp", "sl"]
###   om_apply_func(
###       fn_aroon, 
###       # defaults------------------------:
###       stratToUse       = 'revs_long', 
###       atrMultiplierTP = 5,
###       atrMultiplierSL = 2)
###   n indicator passing params, get results for entries/exits 3333333333333333333333333333333333333333333333333333333333
###   lts = ind_aroon.run(
###       close = df_ohlcv_close10m, 
###       # force defaults by commenting below-------
###       stratToUse = ['revs_long', 'revs_short', 'cont_long', 'cont_short'],
###       atrMultiplierTP = [5, 10],
###       atrMultiplierSL = [1.5, 2, 3],
###       param_product=True)
###      eate entries/exits for portfolio 44444444444444444444444444444444444444444444444444444444444444444444444444444444444
###   ntries       = results.side ==  1
###   hort_entries = results.side == -1
###   p            = results.tp
###   l            = results.sl
###      ntries       =       df_entries.to_numpy()
###   hort_entries = df_short_entries.to_numpy()
###   p            =            df_tp.to_numpy()
###   l            =            df_sl.to_numpy()
###      hlc_close5m = df_ohlcv_close10m.to_numpy()
###   hlc_high5m  = df_ohlcv_high10m.to_numpy()
###   hlc_low5m   = df_ohlcv_low10m.to_numpy()
###      t
###   adjust_sl_func_nb(c, *adjust_sl_args):
###   sl_stopPrice_orig = np_sl[c.init_i, c.col]
###   close_now         = c.curr_price
###   sl_stopPercent_new = abs((sl_stopPrice_orig - close_now)      /close_now)
###   sl_stop            = sl_stopPercent_new
###   if 1 == 1:
###       return sl_stop, False
###   return c.curr_stop, c.curr_trail
###   t
###   adjust_tp_func_nb(c, *adjust_tp_args):                  
###   tp_stopPrice_orig  = np_tp[c.init_i, c.col]               
###   close_now         = c.init_price
###   tp_stopPercent_new = abs((tp_stopPrice_orig - close_now)/close_now)
###   tp_stop            = tp_stopPercent_new
###      ### print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")
###   if 2 == 2:
###       return tp_stop
###   return c.curr_stop
###      rtfolio takes in entries/exits 5555555555555555555555555555555555555555555555555555555555555555555555555555555555555
###    vbt.Portfolio.from_signals(
###       close         = df_ohlcv_close10m, 
###       entries       = df_entries, 
###       exits         = False,
###       short_entries = df_short_entries, 
###       short_exits   = False,
###       upon_opposite_entry='Reverse',
###       adjust_sl_func_nb=adjust_sl_func_nb,
###       adjust_sl_args=(np_ohlc_high5m, np_ohlc_low5m, np_sl),
###       adjust_tp_func_nb=adjust_tp_func_nb,
###       adjust_tp_args=(np_ohlc_high5m, np_ohlc_low5m, np_tp)
###       ) 
###         sts: entry/exits/trades/positions/orders (closedPNL)========================
###   s of trades/orders/allParamsStats
###   radesListALL = pf.entry_trades.records_readable
###   llParamsStats = pf.stats(agg_func=None)
###   vs of trades/orders/allParamsStats
###   radesListALL.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/tradesALL.csv')
###   llParamsStats.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/allParamsStats.csv')
###         t("timeStart", timeStart)
###   t("time__End", datetime.datetime.utcnow())
###      v to sql table (from csvToPostgres.py)======================================
###    sqlalchemy import create_engine
###   ection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
###   ne                = connection_SQLAlchemy
###   bleNameOhnePrefix   = "2180715_230903_aroon"       # large |||||||||||||||||||
###   bleNameOhnePrefix   = "230725_230913_aroon"       # large |||||||||||||||||||
###   bleNameOhnePrefix   = "230804_230923_aroon"       # large |||||||||||||||||||
###   bleNameOhnePrefix   = "230814_231003_aroon"
###   bleNameOhnePrefix   = "230824_231013_aroon"
###   bleNameOhnePrefix   = "230903_231023_aroon"
###   eNameOhnePrefix   = "230913_231102_aroon"
###      bleNameOhnePrefix   = "230824_230913_aroon_right" # small |||||||||||||||||||
###   bleNameOhnePrefix   = "230903_230923_aroon_right" # small |||||||||||||||||||
###   bleNameOhnePrefix   = "230913_231003_aroon_right" # small |||||||||||||||||||
###   nameOhneExt_ta  = "tradesALL"
###   Path_ta         = "D:/_/gitRepos/phoenixRisen/ta/f_write/" + filenameOhneExt_ta + ".csv"
###   eName_ta        = "tb_ta_" + tableNameOhnePrefix
###   d.read_csv(fullPath_ta)
###   o_sql(tableName_ta, engine, if_exists='replace')
###      nameOhneExt_aps = "allParamsStats"
###   Path_aps        = "D:/_/gitRepos/phoenixRisen/ta/f_write/" + filenameOhneExt_aps + ".csv"
###   eName_aps       = "tb_aps_" + tableNameOhnePrefix
###   d.read_csv(fullPath_aps)
###   o_sql(tableName_aps, engine, if_exists='replace')
###      t(f'''created tables {tableName_ta} and {tableName_aps} at {datetime.datetime.utcnow()}
###           CREATE INDEX now...
###           
###           CREATE INDEX 
###               ix_column_pnl_entryTimestamp__524right 
###           ON 
###               tb_ta_230301_230524_usdt_right ( 
###                   "Column", 
###                   "PnL", 
###                   "Entry Timestamp" ASC )
###       open vbt_resultsAnalysis\dashboards\scratch_createIndex.pgsql in phoenixRisen_pqSQL.code-workspace
###       ''')
###   