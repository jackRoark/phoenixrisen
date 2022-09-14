#region: data
''' combining vectorbtTwo_thad.py and vectorbtThree_thad.py  (indicatorFacory + 
e,sl,tp)
'''
import vectorbt as vbt
import pandas as pd
import numpy as np
import datetime, time
import talib 
import config_ta
# SELECT_4months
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
# MY data-----------------------------------------------------------------------
df_ohlcv_close = df_ohlcv.copy().\
            groupby('vc_coin')['dp_close']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 
#endregion

# the function 11111111111111111111111111111111111111111111111111111111111111111
def fn_10021deltaPercent(in_close, pn_deltaPercent, pn_emaFastLen):
    print(in_close[-10])
    ema_100pre = vbt.MA.run(in_close, 100).ma.tail(10)
    ema_100 = vbt.MA.run(in_close, 100).ma.to_numpy()[-10:]
    emaFast = vbt.MA.run(in_close, pn_emaFastLen).ma.to_numpy()[-10:]
    print("ema_100pre")
    print(ema_100pre)
    print("ema_100")
    print(ema_100)
    print("emaFast")
    print(emaFast)
    # quit()
    # Percentage Increase = [ (Final Value - Starting Value) / |Starting Value| ] × 100
    # pi                   = ((emaFast      - ema_100)       / ema_100)           * 100
    finalMinusStarting = np.subtract(emaFast, ema_100)
    # startingAbsolute = np.absolute(ema_100)
    fDividedByS = np.divide(finalMinusStarting, ema_100)
    pi          = np.multiply(fDividedByS, 100)[-10:]
    print("pi")
    print(pi)
    deltaPercent_bool = np.where(pi > pn_deltaPercent, 1, 0)
    deltaPercent_bool = np.where(pi < pn_deltaPercent, -1, 0)
    # return deltaPercent_bool
    print(deltaPercent_bool[-100:])
    return 1
# print(fn_10021deltaPercent(in_close, 0.5, 21))

# IndicatorFactory (what to pass into the fn)22222222222222222222222222222222222
# 
ind_10021deltaPercent = vbt.IndicatorFactory(
    class_name="cn_10021deltaPercent",
    short_name="sn_10021deltaPercent",
    input_names=["in_close"],
    param_names=["pn_deltaPercent", "pn_emaFastLen"],
    output_names=["on_signal"]
).from_apply_func(
    fn_10021deltaPercent, 
    pn_deltaPercent = 0.5, 
    pn_emaFastLen = 21
)

# run indicator, get results for entries/exits 333333333333333333333333333333333
results = ind_10021deltaPercent.run(
    df_ohlcv_close, 
    pn_deltaPercent = [0.5], 
    pn_emaFastLen = [21],
    param_product=True
)

print(results.on_signal)
quit()


# '''

# # create entries/exits 444444444444444444444444444444444444444444444444444444444
# entries = thisRsiIndicator.rsi_crossed_below(30)
# exits   = thisRsiIndicator.rsi_crossed_above(70)




# pf = vbt.Portfolio.from_signals(
#         df_ohlcv_close, 
#         entries, 
#         exits,
#         # short_entries, 
#         # short_exits,
# #         # sl_stop=0.005,
# #         # tp_stop=0.001, 
        
# #         # fixed_fees=

# #         # sl_stop
# #         # sl_trail
# #         # tp_stop
# #         # stop_entry_price
# #         # stop_exit_price
# #         # upon_stop_exit
# #         # upon_stop_update 
#    adjust_sl_func_nb=no_adjust_sl_func_nb,
#     adjust_sl_args=(),
#     adjust_tp_func_nb=no_adjust_tp_func_nb,
#     adjust_tp_args=(),
# #         ) 

# # # pf.plot().show()

# # print(datetime.datetime.utcnow(), flush=True)
# # print("waiting...")
# # # print(pf.stats(column=10))
# # print(pf.stats(agg_func=None))
# # print(datetime.datetime.utcnow())




# # a=1
# # a



# # # quit()

# # # entry, tp, sl, fees
# ---