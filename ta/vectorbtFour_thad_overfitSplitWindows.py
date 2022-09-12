''' (03:18:21) Avoiding Over-fitting
Vectorbt for beginners - Full Python Course
'''
import vectorbt as vbt
import pandas as pd
import numpy as np
import datetime 

end_time   = datetime.datetime.now()
start_time = end_time - datetime.timedelta(days=1)


btc_price = vbt.YFData.download(
        ['BTC-USD'],
        interval = "1m",
        start = start_time,
        end = end_time, 
        missing_index ='drop').get('Close')
                     # RSI.run(    close, window=Default(14), ewm=Default(False), short_name='rsi', hide_params=None, hide_default=True, **kwargs )
thisRsiIndicator = vbt.RSI.run(btc_price, 21)

entries = thisRsiIndicator.rsi_crossed_below(30)
exits   = thisRsiIndicator.rsi_crossed_above(70)

pf = vbt.Portfolio.from_signals(
        btc_price, 
        entries, 
        exits,
        short_entries, 
        short_exits,
        sl_stop=0.005 ,
        tp_stop=0.001, 
        sl_trail=True) 

pf.plot().show()
