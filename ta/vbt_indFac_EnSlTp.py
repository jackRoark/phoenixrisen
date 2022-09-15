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
print("waiting...")
print(datetime.datetime.utcnow(), flush=True)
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
    # print("df_ohlcv_closevvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
    # print(df_ohlcv_close)
    ema_100 = vbt.MA.run(close, 100).ma.to_numpy()
    emaFast = vbt.MA.run(close, 100).ma.to_numpy()

    # Percentage Increase = [ (Final Value - Starting Value) / |Starting Value| ] × 100
    pi = ((emaFast - ema_100) / ema_100) * 100
    # finalMinusStarting = np.subtract(emaFast, ema_100)
    # startingAbsolute = np.absolute(ema_100)
    # fDividedByS = np.divide(finalMinusStarting, startingAbsolute)
    # pi = np.multiply(fDividedByS, 100)
    print("pi")
    print(pi)
    print("pi shape vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
    print(pi.shape)
    deltaPercent_bool = np.where(pi > deltaPercent,  1, 0)
    deltaPercent_bool = np.where(pi < deltaPercent, -1, 0)
    return deltaPercent_bool
# print(fn_10021deltaPercent(16.82, 0.5, 21))

# IndicatorFactory (what to pass into the fn)22222222222222222222222222222222222
# 
ind_10021deltaPercent = vbt.IndicatorFactory(
    class_name="cn_10021deltaPercent",
    short_name="sn",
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
    deltaPercent = [1.0, 0.5, 0.2, 0.1], 
    emaFastLen = [9, 21, 55],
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
        entries = entries, 
        exits = False,
        short_entries = short_entries, 
        short_exits = False,
        sl_stop=0.10,
        tp_stop=0.10
        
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
print("pf.total_return()vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv") #ok
pf.total_return().sort_values()
print(pf.total_return()) #ok
# print("'pf.stats(metrics=['total_return', 'win_rate'], column=1)'") #ok
# print(pf.stats(metrics=['total_return', 'win_rate'], column=1)) #ok
print(pf.stats(column=0)) #ok
# pf.plot_trades(column=0))
# pf.plot(column=0).show() #nope
# pf.plot_orders(column=1).show() #nope


# pf[0].qs.plot_snapshot(column=0)





# # # print(pf.stats(column=10))
# # print(pf.stats(agg_func=None))
print(datetime.datetime.utcnow())



# # # entry, tp, sl, fees
# ---