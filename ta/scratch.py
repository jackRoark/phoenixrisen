
# from some other scratch

import vectorbt as vbt
import pandas as pd
import numpy as np
import datetime 
import talib 
talib_indicators = vbt.IndicatorFactory.get_talib_indicators() 
for talib_indicator in talib_indicators:
    if talib_indicator.find('AROON') > -1: #case sensitive
        print(talib_indicator)
    else:
        # print("nothing")
        pass

aroon = vbt.IndicatorFactory.from_talib('AROON')
help(aroon.run)
run(high, low, timeperiod=Default(14), short_name='aroon', hide_params=None, hide_default=True, **kwargs) method of vectorbt.indicators.factory.MetaIndicatorBase instance
    Run `AROON` indicator.

    * Inputs: `high`, `low`
    * Parameters: `timeperiod`
    * Outputs: `aroondown`, `aroonup`
