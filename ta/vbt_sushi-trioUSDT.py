''' vbt_sushi-trio.py (from vbt_rsi3atr3.py)
this is the vbt version of ma-220-309

set venv like this D:\_\gitRepos\phoenixRisen>ta\venv_vectorbt\Scripts\activate
run like this (cd to ta): 
    (venv_vectorbt) D:\_\gitRepos\phoenixRisen\ta>d:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe d:/_/gitRepos/phoenixRisen/ta/vbt_sushi-trioUSDT.py
    and with the interpreter set as the one in venv_vectorbt\Scripts as well (d:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe)
'''
import vectorbt as vbt
import pandas as pd
# pd.set_option('display.max_rows', 1001)
# pd.set_option('display.max_columns', 1002)
# pd.set_option('display.width', 1003)
# pd.set_option('display.max_colwidth', 150)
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
def fn_sushiTrio(close, stratToUse, atrMultiplierTP, atrMultiplierSL):    
    # atr ======================================================================
    ATR_indic = vbt.IndicatorFactory.from_talib('ATR')
    atr_indicResults = ATR_indic.run(
                    high=df_ohlcv_high10m,
                    low=df_ohlcv_low10m,
                    close=close,
                    timeperiod=14)
    atr = atr_indicResults.real
    bandUpperTP = (close + atr * atrMultiplierTP).to_numpy()
    bandLowerTP = (close - atr * atrMultiplierTP).to_numpy() 
    bandUpperSL = (close + atr * atrMultiplierSL).to_numpy()
    bandLowerSL = (close - atr * atrMultiplierSL).to_numpy() 
    # replace nans mit zeros
    bandUpper_ohneNaNsTP = np.nan_to_num(bandUpperTP)   
    bandLower_ohneNaNsTP = np.nan_to_num(bandLowerTP)  
    bandUpper_ohneNaNsSL = np.nan_to_num(bandUpperSL)   
    bandLower_ohneNaNsSL = np.nan_to_num(bandLowerSL)   
    # MAs ======================================================================
    ema005_df = vbt.MA.run(df_ohlcv_close10m,   5, ewm=True).ma
    ema009_df = vbt.MA.run(df_ohlcv_close10m,   9, ewm=True).ma
    ema013_df = vbt.MA.run(df_ohlcv_close10m,  13, ewm=True).ma    
    ema100_df = vbt.MA.run(df_ohlcv_close10m, 100, ewm=True).ma
    ema055_df = vbt.MA.run(df_ohlcv_close10m,  55, ewm=True).ma
    ema021_df = vbt.MA.run(df_ohlcv_close10m,  21, ewm=True).ma
    ema005_np = ema005_df.to_numpy() 
    ema009_np = ema009_df.to_numpy() 
    ema013_np = ema013_df.to_numpy() 
    ema100_np = ema100_df.to_numpy() 
    ema055_np = ema055_df.to_numpy() 
    ema021_np = ema021_df.to_numpy() 
    # the building blocks for the individual strats ============================
    # triangleS (top triangle slope) --------------------------------------- 1/4
    maFanBull_spread = (np.roll(ema005_np, 1, axis=0) < ema005_np) & (np.roll(ema009_np, 1, axis=0) < ema009_np) & (np.roll(ema013_np, 1, axis=0) < ema013_np)
    maFanBear_spread = (np.roll(ema005_np, 1, axis=0) > ema005_np) & (np.roll(ema009_np, 1, axis=0) > ema009_np) & (np.roll(ema013_np, 1, axis=0) > ema013_np)
    # tics (21, 55, 100) --------------------------------------------------- 2/4
    bigFan_L = (ema021_np > ema055_np) & (ema055_np > ema100_np)
    bigFan_S = (ema021_np < ema055_np) & (ema055_np < ema100_np)
    # dots (55 GT/LT hist plus/minus) -------------------------------------- 3/4
    barsBack     = 13
    percent      = 0.001
    percentGT    = 1+percent#//1.001
    percentLT    = 1-percent#//0.999
    historical55 = np.roll(ema055_np, barsBack, axis=0)
    historicalPlus  = historical55 * percentGT
    historicalMinus = historical55 * percentLT
    current55_GT_historicalPlus  = ema055_np > historicalPlus
    current55_LT_historicalMinus = ema055_np < historicalMinus
    # triangleO (bottom triangle order) ------------------------------------ 4/4
    maFanBull_order = (ema005_np > ema009_np)    & (ema009_np > ema013_np)
    maFanBear_order = (ema005_np < ema009_np)    & (ema009_np < ema013_np)
    maFanBoth_order = (maFanBull_order == False) & (maFanBear_order == False) #yellow
    # the strats ===============================================================
    trio_long_rgg = (
        np.roll(maFanBear_spread             , 2, axis=0) & # red   triangle **
        np.roll(maFanBull_spread             , 1, axis=0) & # green triangle         
        np.roll(maFanBull_spread             , 0, axis=0) & # green triangle       
        np.roll(bigFan_S                     , 2, axis=0) & # red tic
        np.roll(bigFan_S                     , 1, axis=0) & # red tic
        np.roll(bigFan_S                     , 0, axis=0) & # red tic
        np.roll(current55_LT_historicalMinus , 2, axis=0) & # red dot
        np.roll(current55_LT_historicalMinus , 1, axis=0) & # red dot
        np.roll(current55_LT_historicalMinus , 0, axis=0) & # red dot
        np.roll(maFanBear_order              , 2, axis=0) & # red    triangle
        np.roll(maFanBoth_order              , 1, axis=0) & # yellow triangle
        np.roll(maFanBull_order              , 0, axis=0)   # green  triangle
    )
    trio_long_ggg = (
        np.roll(maFanBull_spread             , 2, axis=0) & # green triangle
        np.roll(maFanBull_spread             , 1, axis=0) & # green triangle
        np.roll(maFanBull_spread             , 0, axis=0) & # green triangle
        np.roll(bigFan_S                     , 2, axis=0) & # red tic
        np.roll(bigFan_S                     , 1, axis=0) & # red tic
        np.roll(bigFan_S                     , 0, axis=0) & # red tic
        np.roll(current55_LT_historicalMinus , 2, axis=0) & # red dot
        np.roll(current55_LT_historicalMinus , 1, axis=0) & # red dot
        np.roll(current55_LT_historicalMinus , 0, axis=0) & # red dot
        np.roll(maFanBear_order              , 2, axis=0) & # red    triangle
        np.roll(maFanBoth_order              , 1, axis=0) & # yellow triangle
        np.roll(maFanBull_order              , 0, axis=0)   # green  triangle
    )
    trio_short_grr = (
        np.roll(maFanBull_spread           , 2, axis=0) & # green triangle
        np.roll(maFanBear_spread           , 1, axis=0) & # red   triangle **
        np.roll(maFanBear_spread           , 0, axis=0) & # red   triangle **
        np.roll(bigFan_L                   , 2, axis=0) & # green tic
        np.roll(bigFan_L                   , 1, axis=0) & # green tic
        np.roll(bigFan_L                   , 0, axis=0) & # green tic
        np.roll(current55_GT_historicalPlus, 2, axis=0) & # green dot
        np.roll(current55_GT_historicalPlus, 1, axis=0) & # green dot
        np.roll(current55_GT_historicalPlus, 0, axis=0) & # green dot
        np.roll(maFanBull_order            , 2, axis=0) & # green  triangle **
        np.roll(maFanBoth_order            , 1, axis=0) & # yellow triangle
        np.roll(maFanBear_order            , 0, axis=0)   # green  triangle **
    )
    trio_short_rrr = (
        np.roll(maFanBear_spread           , 2, axis=0) & # red triangle
        np.roll(maFanBear_spread           , 1, axis=0) & # red triangle         
        np.roll(maFanBear_spread           , 0, axis=0) & # red triangle       
        np.roll(bigFan_L                   , 2, axis=0) & # green tic
        np.roll(bigFan_L                   , 1, axis=0) & # green tic
        np.roll(bigFan_L                   , 0, axis=0) & # green tic
        np.roll(current55_GT_historicalPlus, 2, axis=0) & # green dot
        np.roll(current55_GT_historicalPlus, 1, axis=0) & # green dot
        np.roll(current55_GT_historicalPlus, 0, axis=0) & # green dot
        np.roll(maFanBull_order            , 2, axis=0) & # green  triangle **
        np.roll(maFanBoth_order            , 1, axis=0) & # yellow triangle
        np.roll(maFanBear_order            , 0, axis=0)   # green  triangle **
    )
    quad_long_gggg = (
        np.roll(maFanBull_spread            , 3, axis=0) & # green triangle
        np.roll(maFanBull_spread            , 2, axis=0) & # green triangle
        np.roll(maFanBull_spread            , 1, axis=0) & # green triangle         
        np.roll(maFanBull_spread            , 0, axis=0) & # green triangle       
        np.roll(bigFan_S                    , 3, axis=0) & # red tic
        np.roll(bigFan_S                    , 2, axis=0) & # red tic
        np.roll(bigFan_S                    , 1, axis=0) & # red tic
        np.roll(bigFan_S                    , 0, axis=0) & # red tic
        np.roll(current55_LT_historicalMinus, 3, axis=0) & # red dot
        np.roll(current55_LT_historicalMinus, 2, axis=0) & # red dot
        np.roll(current55_LT_historicalMinus, 1, axis=0) & # red dot
        np.roll(current55_LT_historicalMinus, 0, axis=0) & # red dot
        np.roll(maFanBear_order             , 3, axis=0) & # red    triangle
        np.roll(maFanBoth_order             , 2, axis=0) & # yellow triangle
        np.roll(maFanBoth_order             , 1, axis=0) & # yellow triangle
        np.roll(maFanBull_order             , 0, axis=0)   # green  triangle
    )
    quad_short_rrrr = (
        np.roll(maFanBear_spread            , 3, axis=0) & # red triangle
        np.roll(maFanBear_spread            , 2, axis=0) & # red triangle
        np.roll(maFanBear_spread            , 1, axis=0) & # red triangle         
        np.roll(maFanBear_spread            , 0, axis=0) & # red triangle       
        np.roll(bigFan_L                    , 3, axis=0) & # green tic
        np.roll(bigFan_L                    , 2, axis=0) & # green tic
        np.roll(bigFan_L                    , 1, axis=0) & # green tic
        np.roll(bigFan_L                    , 0, axis=0) & # green tic
        np.roll(current55_GT_historicalPlus , 3, axis=0) & # green dot
        np.roll(current55_GT_historicalPlus , 2, axis=0) & # green dot
        np.roll(current55_GT_historicalPlus , 1, axis=0) & # green dot
        np.roll(current55_GT_historicalPlus , 0, axis=0) & # green dot
        np.roll(maFanBull_order             , 3, axis=0) & # green  triangle
        np.roll(maFanBoth_order             , 2, axis=0) & # yellow triangle
        np.roll(maFanBoth_order             , 1, axis=0) & # yellow triangle
        np.roll(maFanBear_order             , 0, axis=0)   # red    triangle
    )
    quad_long_rggg = (
        np.roll(maFanBear_spread            , 3, axis=0) & # red   triangle
        np.roll(maFanBull_spread            , 2, axis=0) & # green triangle
        np.roll(maFanBull_spread            , 1, axis=0) & # green triangle         
        np.roll(maFanBull_spread            , 0, axis=0) & # green triangle       
        np.roll(bigFan_S                    , 3, axis=0) & # red tic
        np.roll(bigFan_S                    , 2, axis=0) & # red tic
        np.roll(bigFan_S                    , 1, axis=0) & # red tic
        np.roll(bigFan_S                    , 0, axis=0) & # red tic
        np.roll(current55_LT_historicalMinus, 3, axis=0) & # red dot
        np.roll(current55_LT_historicalMinus, 2, axis=0) & # red dot
        np.roll(current55_LT_historicalMinus, 1, axis=0) & # red dot
        np.roll(current55_LT_historicalMinus, 0, axis=0) & # red dot
        np.roll(maFanBear_order             , 3, axis=0) & # red    triangle
        np.roll(maFanBoth_order             , 2, axis=0) & # yellow triangle
        np.roll(maFanBoth_order             , 1, axis=0) & # yellow triangle
        np.roll(maFanBull_order             , 0, axis=0)   # green  triangle
    )
    quad_short_grrr = (
        np.roll(maFanBull_spread            , 3, axis=0) & # green triangle
        np.roll(maFanBear_spread            , 2, axis=0) & # red   triangle
        np.roll(maFanBear_spread            , 1, axis=0) & # red   triangle         
        np.roll(maFanBear_spread            , 0, axis=0) & # red   triangle       
        np.roll(bigFan_L                    , 3, axis=0) & # green tic
        np.roll(bigFan_L                    , 2, axis=0) & # green tic
        np.roll(bigFan_L                    , 1, axis=0) & # green tic
        np.roll(bigFan_L                    , 0, axis=0) & # green tic
        np.roll(current55_GT_historicalPlus , 3, axis=0) & # green dot
        np.roll(current55_GT_historicalPlus , 2, axis=0) & # green dot
        np.roll(current55_GT_historicalPlus , 1, axis=0) & # green dot
        np.roll(current55_GT_historicalPlus , 0, axis=0) & # green dot
        np.roll(maFanBull_order             , 3, axis=0) & # green  triangle
        np.roll(maFanBoth_order             , 2, axis=0) & # yellow triangle
        np.roll(maFanBoth_order             , 1, axis=0) & # yellow triangle
        np.roll(maFanBear_order             , 0, axis=0)   # red    triangle
    )
    # to determine sides (and opposites?)=======================================
    # if strat x, along with its side, is passed in, assign it its boolean of 
    # whether it triggered or not; also assign the other side a false (brilly)
    if stratToUse == 'trio_long_rgg': # trio_long_rgg
       thisStrat_bull = trio_long_rgg
       thisStrat_bear = False
    if stratToUse == 'trio_long_ggg':
       thisStrat_bull = trio_long_ggg
       thisStrat_bear = False
    if stratToUse == 'trio_short_grr': # trio_short_grr
       thisStrat_bull = False
       thisStrat_bear = trio_short_grr
    if stratToUse == 'trio_short_rrr':
       thisStrat_bull = False
       thisStrat_bear = trio_short_rrr
    if stratToUse == 'quad_long_gggg': # quad_long_gggg
       thisStrat_bull = quad_long_gggg
       thisStrat_bear = False
    if stratToUse == 'quad_short_rrrr':
       thisStrat_bull = False
       thisStrat_bear = quad_short_rrrr
    if stratToUse == 'quad_long_rggg':
       thisStrat_bull = quad_long_rggg
       thisStrat_bear = False
    if stratToUse == 'quad_short_grrr':
       thisStrat_bull = False
       thisStrat_bear = quad_short_grrr

    # for entries=============================================================== $ $ $ $ $ $ $ $ $ $ $ $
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
ind_sushiTrio = vbt.IndicatorFactory(
        class_name="cn_sushiTrio",
        short_name="sn",
        input_names=["close"],#I'm not passing in the other 3 price arrays-->you should
        param_names=['stratToUse', 'atrMultiplierTP', 'atrMultiplierSL'],
        output_names=["side", "tp", "sl"]
).from_apply_func(
        fn_sushiTrio, 
        # defaults------------------------:
        stratToUse       = 'trio_long_rgg', 
        atrMultiplierTP = 3,
        atrMultiplierSL = 3)
# run indicator passing params, get results for entries/exits 3333333333333333333333333333333333333333333333333333333333
results = ind_sushiTrio.run(
        close = df_ohlcv_close10m, 
        # force defaults by commenting below-------
        stratToUse = ['trio_long_rgg', 'trio_long_ggg', 'trio_short_grr', 'trio_short_rrr', 'quad_long_gggg', 'quad_short_rrrr', 'quad_long_rggg', 'quad_short_grrr'],
        # stratToUse = [ 'quad_long_gggg', 'quad_short_grrr', 'quad_short_rrrr', 'trio_short_rrr'],
        atrMultiplierTP = [2, 3, 4, 5 ,6, 7, 8], #[2, 3, 4, 5 ,6, 7, 8]
        atrMultiplierSL = [8, 7, 6, 5, 4, 3, 2], #[8, 7, 6, 5, 4, 3, 2]
        param_product=True)

# create entries/exits for portfolio 44444444444444444444444444444444444444444444444444444444444444444444444444444444444
df_entries       = results.side ==  1
df_short_entries = results.side == -1
df_tp            = results.tp
df_sl            = results.sl

np_entries       =       df_entries.to_numpy()#[14:43,0:]
np_short_entries = df_short_entries.to_numpy()#[14:43,0:]
np_tp            =            df_tp.to_numpy()#[14:43,0:]
np_sl            =            df_sl.to_numpy()#[14:43,0:]

np_ohlc_close5m = df_ohlcv_close10m.to_numpy()#[14:43,0:]
np_ohlc_high5m  = df_ohlcv_high10m.to_numpy()#[14:43,0:]
np_ohlc_low5m   = df_ohlcv_low10m.to_numpy()#[14:43,0:]

@njit
def adjust_sl_func_nb(c, *adjust_sl_args):
    # calculated by me at time of entry
    sl_stopPrice_orig = np_sl[c.init_i, c.col]
    # from time of exit
    # close_now         = c.val_price_now
    # I don't know why but it turns out you have to add/sub the percentage to 
    # the current stop price, not the current close
    close_now         = c.curr_price
    # stop must adjust per new close (difference as a percentage)
    sl_stopPercent_new = abs((sl_stopPrice_orig - close_now)      /close_now)

    sl_stop            = sl_stopPercent_new
    ### print("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
    ### print("sl sl sl vvvvvvvvvvvvvvvvvvvvvvvvvv")
    ### if not np.isnan(c.curr_price):                           # BUY     tv     SELL
    ###     print("\nc.i, c.col :::::::::", c.i,      c.col   )# 2431 0         2445 0
    ###     print("c.init_i, c.col ::  ::", c.init_i, c.col   )# 2430 0         2430 0
    ###     print("sl_stopPrice_orig   ::", sl_stopPrice_orig )# 6.938   6.937  6.938 ok, but no change?
    ###     print("close_now           ::", close_now         )# 6.969          6.946 ok! closeOrig,closeNow
    ###     print("curr_price          ::", c.curr_price      )# 6.972   6.972  6.972 Current stop price.
    ###     print("init_price,         ::", c.init_price,     )# 6.972          6.972 initial stop price
    ###     print("sl_stopPercent_new  ::", sl_stopPercent_new)
    ### else:
    ###     print("curr_price was nan")
    if 1 == 1:
        return sl_stop, False
    return c.curr_stop, c.curr_trail
# just keep in mind that these funtions affect only the entry and exits, but 
# they do indeed after both at the same time
@njit
def adjust_tp_func_nb(c, *adjust_tp_args):                  
    tp_stopPrice_orig  = np_tp[c.init_i, c.col]       #CORRECT              
    # tp_stopPrice_origB = np_tp[c.i, c.col]                     
    # close_now         = c.val_price_now                      
    close_now         = c.init_price # see comment above, however, don't have curr_price so using init_price
    tp_stopPercent_new = abs((tp_stopPrice_orig - close_now)/close_now)
    tp_stop            = tp_stopPercent_new

    # tp_stopPercent_val = abs((tp_stopPrice_orig - c.val_price_now)/c.val_price_now)
    # tp_stopPercent_ini = abs((tp_stopPrice_orig - c.init_price)   /c.init_price)

    # tp_stopPRICE_val_val = tp_stopPercent_val * c.val_price_now + c.val_price_now###
    # tp_stopPRICE_val_ini = tp_stopPercent_val * c.init_price    + c.init_price

    # tp_stopPRICE_ini_val = tp_stopPercent_ini * c.val_price_now + c.val_price_now
    # tp_stopPRICE_ini_ini = tp_stopPercent_ini * c.init_price    + c.init_price######

    ### print("tp tp tp vvvvvvvvvvvvvvvvvvvvvvvvvvvv")
    ### # if not np.isnan(c.curr_price):                         
    ### print("\nc.i, c.col :::::::::", c.i,      c.col   )
    ### print("c.init_i, c.col ::  ::", c.init_i, c.col   )
    ### print("tp_stopPrice_orig   ::", tp_stopPrice_orig )
    ### print("tp_stopPrice_origB  ::", tp_stopPrice_origB)
    ### print("close_now           ::", close_now         )
    ### print("c.val_price_now     ::", c.val_price_now   )
    ### print("init_price,         ::", c.init_price,     )
    ### print("curr_stop,          ::", "n/a on tp       ")
    ### print("tp_stopPercent_new  ::", tp_stopPercent_new)
    ### 
    ### print("tp_stopPercent_val  ::", tp_stopPercent_val)
    ### print("tp_stopPercent_ini  ::", tp_stopPercent_ini)
    ### 
    ### print("tp_stopPRICE_val_val::", tp_stopPRICE_val_val)#
    ### print("tp_stopPRICE_val_ini::", tp_stopPRICE_val_ini)
    ### 
    ### print("tp_stopPRICE_ini_val::", tp_stopPRICE_ini_val)
    ### print("tp_stopPRICE_ini_ini::", tp_stopPRICE_ini_ini)#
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
        upon_opposite_entry='ignore',
        adjust_sl_func_nb=adjust_sl_func_nb,
        adjust_sl_args=(np_ohlc_high5m, np_ohlc_low5m, np_sl),
        adjust_tp_func_nb=adjust_tp_func_nb,
        adjust_tp_args=(np_ohlc_high5m, np_ohlc_low5m, np_tp)
        )         
##### # quit()
##### # pf parameters and metrics 66666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666
##### # ====(parameters on ALL metrics is under "lists" below)========================
##### # all parameters on a specific metric, sorted/grouped by params, 
##### totalReturns = pf.total_return()
##### # then sorted by metric DESC
##### # totalReturns_sorted = totalReturns.sort_values(ascending=False)
##### # write both to "totalReturns.txt" total first, then append...
##### f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/totalReturns.txt", "w")
##### f.write("**total_return** on all parameters combinations for all coins\n"
#####         "(then sorted DESC afterwards)\n\n" +
#####         # str(totalReturns) + "\n\n" + 
#####         # str(totalReturns_sorted) +  "\n\n" + 
#####         "see db tb_allParamsStats" 
#####         )
##### f.close()
##### #see bottom, "# lists:..."
##### 
##### # ...metrics (just 4) on ALL coins together for a summary
##### str_metricsStatsPortfolio = pf.stats(metrics=[
#####                         'start_value', 
#####                         'end_value' ,
#####                         'total_return' ,
#####                         'win_rate'
#####                         ], group_by=True).to_string()
##### # append to above file
##### f_metrics1 = open("D:/_/gitRepos/phoenixRisen/ta/f_write/totalReturns.txt", "a")  # append mode
##### f_metrics1.write("\n\n" + str_metricsStatsPortfolio)
##### f_metrics1.close()
##### 
##### # pf stats (portfolio/trades/orders)============================================
##### #region: foo
##### stats_portfolio = pf.stats(group_by=True).to_string()
##### f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/stats_portfolioTradesOrders.txt", "w")
##### f.write("\n\n" + stats_portfolio)
##### f.close()
##### # intead of stats again for trades, just get metrics for
##### # the ones not found in stats for portfolio above             
##### stats_trades = pf.trades.stats(group_by=True)  
##### # print(stats_trades)
##### str_metricsStatsTrades = pf.trades.stats(metrics=[
#####                     'first_trade_start',
#####                     'last_trade_end',
#####                     'coverage',
#####                     'overlap_coverage',
#####                     'total_records',
#####                     'total_long_trades',
#####                     'total_short_trades',
#####                     'winning_streak',
#####                     'losing_streak',
#####                     'sqn'
#####                     ], group_by=True).to_string()
##### f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/stats_portfolioTradesOrders.txt", "a")  # append mode
##### f.write("\n\n\nfrom TRADES.stats, not found above:\n\n" + str_metricsStatsTrades)
##### f.close()
##### # and the same goes for orders
##### str_metricsStatsOrders = pf.orders.stats(metrics=[
#####                     'total_buy_orders',
#####                     'total_sell_orders',
#####                     'min_size',
#####                     'max_size',
#####                     'avg_size',
#####                     'avg_buy_size',
#####                     'avg_sell_size',
#####                     'avg_buy_price',
#####                     'avg_sell_price',
#####                     'total_fees',
#####                     'min_fees',
#####                     'max_fees',
#####                     'avg_fees',
#####                     'avg_buy_fees',
#####                     'avg_sell_fees'
#####                     ], group_by=True).to_string()
##### f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/stats_portfolioTradesOrders.txt", "a")  # append mode
##### f.write("\n\n\nfrom ORDERS.stats, not found above:\n\n" + 
#####         str_metricsStatsOrders +  "\n\n" + 
#####         "start time:::" + str(timeStart) + "\n" +
#####         "  end time:::" + str(datetime.datetime.utcnow()))
##### f.close()
##### #endregion
##### #### 
#### # pf stats (portfolio/trades/orders)=====**** WINNER only ****==================
#### # and the winner is:
#### indexOfMax = totalReturns.idxmax()
#### indexOfMax = (indexOfMax)
#### stats_portfolio_WINNER = pf[indexOfMax].stats().to_string()
#### f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/stats_portfolioTradesOrders_WINNER.txt", "w")
#### str_metricsStatsOrders_WINNER = pf[indexOfMax].stats(metrics=[
####                         'start_value', 
####                         'end_value' ,
####                         'total_return' ,
####                         'win_rate'
####                     ]).to_string()
#### f.write(str_metricsStatsOrders_WINNER +  "\n\n")
#### f.write('[WINNER: ' + str(indexOfMax) + ']\n\n' + stats_portfolio_WINNER)
#### str_metricsStatsTrades_WINNER = pf[indexOfMax].trades.stats(metrics=[
####                     'first_trade_start',
####                     'last_trade_end',
####                     'coverage',
####                     'overlap_coverage',
####                     'total_records',
####                     'total_long_trades',
####                     'total_short_trades',
####                     'winning_streak',
####                     'losing_streak',
####                     'sqn'
####                     ]).to_string()
#### f.write("\n\n\n[WINNER] from TRADES.stats, not found above:\n\n" + str_metricsStatsTrades_WINNER)
#### str_metricsStatsOrders_WINNER = pf[indexOfMax].orders.stats(metrics=[
####                     'total_buy_orders',
####                     'total_sell_orders',
####                     'min_size',
####                     'max_size',
####                     'avg_size',
####                     'avg_buy_size',
####                     'avg_sell_size',
####                     'avg_buy_price',
####                     'avg_sell_price',
####                     'total_fees',
####                     'min_fees',
####                     'max_fees',
####                     'avg_fees',
####                     'avg_buy_fees',
####                     'avg_sell_fees'
####                     ]).to_string()
#### f.write("\n\n\n[WINNER] from ORDERS.stats, not found above:\n\n" + 
####         str_metricsStatsOrders_WINNER +  "\n\n" + 
####         "start time:::" + str(timeStart) + "\n" +
####         "  end time:::" + str(datetime.datetime.utcnow()))
#### f.close()
#### str_metricsStatsPortfolio = pf.stats(metrics=[
####                         'start_value', 
####                         'end_value' ,
####                         'total_return' ,
####                         'win_rate'
####                         ], group_by=True).to_string()

# lists: entry/exits/trades/positions/orders (closedPNL)========================
# switch these 2 on/off
# df_entries.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/entries.csv')
# df_short_entries.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/short_entries.csv')
# dfs of trades/orders/allParamsStats
# df_tradesList    = pf[indexOfMax].entry_trades.records_readable # gotta go to csv first because directly to db fucks the date format
df_tradesListALL = pf.entry_trades.records_readable
# df_ordersList = pf[indexOfMax].orders.records_readable
df_allParamsStats = pf.stats(agg_func=None)
# csvs of trades/orders/allParamsStats
# df_tradesList.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/trades.csv')
df_tradesListALL.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/tradesALL.csv')
# df_ordersList.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/orders.csv') 
df_allParamsStats.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/allParamsStats.csv')

# #  charts========================================================================
#### names = {'variable':f'{str(indexOfMax)}'}
# # 3 charts (ord,pnl,cum)
# pf[indexOfMax].plot().update_layout(width=1820, height=851, xaxis_title=names['variable']).show() #-->WAS CRASHING
# # cum returns
#### pf[indexOfMax].plot_cum_returns(width=1820, height=800, xaxis_title=names['variable']).show() 
# # boxes
# pf[indexOfMax].plot_trades().update_layout(width=1820, height=851, xaxis_title=names['variable']).show() 
# # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

print("timeStart", timeStart)
print("time__End", datetime.datetime.utcnow())

# csv to sql table (from csvToPostgres.py)======================================
from sqlalchemy import create_engine
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine                = connection_SQLAlchemy
# tableNameOhnePrefix   = "230516_230705_usdt"       # large |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230526_230715_usdt"       # large |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230605_230725_usdt"       # large |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230615_230804_usdt"       # large |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230625_230814_usdt"       # large |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230705_230824_usdt"       # large |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230715_230903_usdt"       # large |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230725_230913_usdt"       # large |||||||||||||||||||||||||| done 
# tableNameOhnePrefix   = "230804_230923_usdt"       # large |||||||||||||||||||||||||| done F O R   L I V E tomorrow

# tableNameOhnePrefix   = "230625_230715_usdt_right" # small |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230705_230725_usdt_right" # small |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230715_230804_usdt_right" # small |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230725_230814_usdt_right" # small |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230804_230824_usdt_right" # small |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230814_230903_usdt_right" # small |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230824_230913_usdt_right" # small |||||||||||||||||||||||||| done
# tableNameOhnePrefix   = "230903_230923_usdt_right" # small |||||||||||||||||||||||||| 
tableNameOhnePrefix   = "230913_231003_usdt_right" # small |||||||||||||||||||||||||| F O R   L I V E tomorrow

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
