import json, datetime

import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *

from tradingview_ta import TA_Handler, Interval#, Exchange
json_tv = {
    "bandLower": "0.60",
    "bandUpper": "0.70",
    "close": "2.203",
    "m_sr": "passedLong-sr",
    "origin": "tv",
    "side": "buy",
    "tf1": "2.172",
    "tf1[5]": "2.172",
    "tf2": "2.611",
    "tf2[5]": "2.611",
    "thisTimeBarClose": "2024.03.26 23:46:00",	
    "ticker": "ADAUSD"
}
thisCoin = "ada"
output = TA_Handler(
                    symbol= thisCoin.upper() + 'USDPERP', 
                    screener = 'crypto', 
                    exchange = 'PHEMEX',
                    interval = Interval.INTERVAL_5_MINUTES
                    )

thisTime             = output.get_analysis().time
thisSummary          = output.get_analysis().summary 
thisOscillators      = output.get_analysis().oscillators
thisMoving_averages  = output.get_analysis().moving_averages
thisIndicators       = output.get_analysis().indicatorsimport sys
sys.path.append('C:\\Users\\newye\\AppData\\Local\\Programs\\Python\\Python310\\lib\\site-packages')
# don't know why but I had to do above-->the above folder is not where ccxt is (?)
from tradingview_ta import TA_Handler, Interval

# get tradingview recomm and insert as nested
def fn_insert_tvRecomm_into_jsonFromTV(jsonFromTV):

    tvRecommObject = TA_Handler(
                    symbol= jsonFromTV.get("ticker"), 
                    screener = 'crypto', 
                    exchange = 'PHEMEX',
                    interval = Interval.INTERVAL_5_MINUTES
                    )

    thisTime             = tvRecommObject.get_analysis().time
    thisSummary          = tvRecommObject.get_analysis().summary 
    thisOscillators      = tvRecommObject.get_analysis().oscillators
    thisMoving_averages  = tvRecommObject.get_analysis().moving_averages
    thisIndicators       = tvRecommObject.get_analysis().indicators

    thisTimeFixed = str(thisTime)

    # inserts nested
    json_tv['tvRecomm'] = {'time': thisTimeFixed, 
                           'summary': thisSummary, 
                           'oscillators': thisOscillators, 
                           'moving_averages': thisMoving_averages, 
                           'indicators': thisIndicators
                          }
# print(json_tv)
# print(thisTime)
# print(thisTimeFixed)
# quit()

# strDumped = json.dumps(json_tv, indent=4)
# print(strDumped)

thisTimeFixed = str(thisTime)
# inserts at level 2
json_tv['tvRecomm'] = {'time': thisTimeFixed, 
                       'summary': thisSummary, 
                       'oscillators': thisOscillators, 
                       'moving_averages': thisMoving_averages, 
                       'indicators': thisIndicators
                      }
# print(json_tv)
# print(thisTime)
# print(thisTimeFixed)
# quit()

# strDumped = json.dumps(json_tv, indent=4)
# print(strDumped)

fn_jsonResultsToFile("tv_recomm", json_tv, sort_keys=False)