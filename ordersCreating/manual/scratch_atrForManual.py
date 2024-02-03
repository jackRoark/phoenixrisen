
import vectorbt as vbt
import pandas as pd

ATR_indic = vbt.IndicatorFactory.from_talib('ATR')
atr_indicResults = ATR_indic.run(
                high=df_ohlcv_high10m,
                low=df_ohlcv_low10m,
                close=df_ohlcv_close10m,
                timeperiod=14)
atr = atr_indicResults.real