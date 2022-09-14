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
def fn_10021deltaPercent(close, deltaPercent, emaFastLen):
    print("df_ohlcv_closevvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
    print(df_ohlcv_close)
    ema_100 = vbt.MA.run(close, 100).ma.to_numpy()
    emaFast = vbt.MA.run(close, emaFastLen).ma.to_numpy()
    print("ema_100")
    print(ema_100)
    print("ema_100 shape vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
    print(ema_100.shape)
    print("emaFast")
    print(emaFast)
    print("emaFast shape vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
    print(emaFast.shape)

    # Percentage Increase = [ (Final Value - Starting Value) / |Starting Value| ] × 100
    # pi = ((emaFast - ema_100) / ema_100) * 100
    finalMinusStarting = np.subtract(emaFast, ema_100)
    startingAbsolute = np.absolute(ema_100)
    fDividedByS = np.divide(finalMinusStarting, startingAbsolute)
    pi = np.multiply(fDividedByS, 100)
    print("pi")
    print(pi)
    print("pi shape vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
    print(pi.shape)
    deltaPercent_bool = np.where(pi > deltaPercent,  1, 0)
    deltaPercent_bool = np.where(pi < deltaPercent, -1, 0)
    return deltaPercent_bool
# print(fn_10021deltaPercent(0.5, 21))

# IndicatorFactory (what to pass into the fn)22222222222222222222222222222222222
# 
ind_10021deltaPercent = vbt.IndicatorFactory(
    class_name="cn_10021deltaPercent",
    short_name="sn_10021deltaPercent",
    input_names=["close"],
    param_names=["deltaPercent","emaFastLen"],
    output_names=["on_signal"]
).from_apply_func(
    fn_10021deltaPercent, 
    deltaPercent = 0.5, 
    emaFastLen = 21
)

# run indicator, get results for entries/exits 333333333333333333333333333333333
results = ind_10021deltaPercent.run(
    df_ohlcv_close, 
    deltaPercent = [0.5], 
    emaFastLen = [21],
    param_product=True
)

print("results.on_signalvvvvvvvvvvvvvvvvvvvvvvvvv")
print(results.on_signal)

# create entries/exits 444444444444444444444444444444444444444444444444444444444
entries         = results.on_signal ==  1
short_entries   = results.on_signal == -1


print("entries/short_entries vvvvvvvvvvvvvvvvvvvvvvvvv")
print(entries      )
print(short_entries)


pf = vbt.Portfolio.from_signals(
        df_ohlcv_close, 
        entries, 
        # exits,
        short_entries, 
        # short_exits,
        sl_stop=0.005,
        tp_stop=0.001
        
#         # fixed_fees=

#         # sl_stop
#         # sl_trail
#         # tp_stop
#         # stop_entry_price
#         # stop_exit_price
#         # upon_stop_exit
#         # upon_stop_update 
#    adjust_sl_func_nb=no_adjust_sl_func_nb,
#     adjust_sl_args=(),
#     adjust_tp_func_nb=no_adjust_tp_func_nb,
#     adjust_tp_args=(),
        ) 
print("pf.total_return()")
print(pf.total_return())
print("'pf.stats(metrics=['total_return', 'win_rate'], column=1)'")
print(pf.stats(metrics=['total_return', 'win_rate'], column=1))
# pf.plot_orders(column=1).show()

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