# functions not used in live~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# in file calling this, insert:
# import sys
# sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
# from myFunctions import *

# might also want to add this to the bottom so you can ctrl+clcik to open the 
# json file:
# printed1 = fn_jsonResultsToFile("balance", balance, True, False, False)
# print("printed:: balance: ", printed1)


import datetime
import json
import re
import requests

# from supertrend-bot2/morePhemexOrderStuff/writeVariableValueOrJsonToFile.py
def fn_jsonResultsToFile(nameForFile, theData, inboundIsJSON=True, appendDateSuffix=True, sort_keys=True):

    thisNow = datetime.datetime.now()
    if inboundIsJSON:
        ext = '.json'
    else:
        ext = '.txt'
    if appendDateSuffix:
        spacetime = "_" + thisNow.strftime('%y%m%d_%H%M') 
    else:
        spacetime = ""

    thisDirectory = "D:/_/gitRepos/phoenixRisen/jsonReturned/"
    thisFileName  = thisDirectory + nameForFile + spacetime + ext
    # inboundIsJSON = True

    # from _ttps://stackoverflow.com/questions/12309269/how-do-i-write-json-data-to-a-file
    with open(thisFileName, 'w', encoding='utf-8') as f:
        if inboundIsJSON:
            json.dump(theData, f, ensure_ascii=False, indent=4, sort_keys=sort_keys)
        else:
            f.write(theData)
    return thisFileName


def fn_decimalize(string, decimalPlaces, descale=False):
    if string is not None:
        try:
            floated     = float(string)
            if descale:
                descaled = floated/10000
                rounded  = round(descaled, decimalPlaces)
            else:
                rounded  = round(floated, decimalPlaces)
            
            zeros = f'.{decimalPlaces}f'                        
            decimalized = f'{rounded:,{zeros}}'            

            return decimalized

        except ValueError:
            return "nope"
    else:
        return "none"

# see jupyter: epoch to hhmm ss milli micro #nano; rquests url json
# used in signals_aa.py
def fn_timeMicro(epochNanoseconds, range="hourToMicroseconds"):
    if epochNanoseconds is not None:
        if len(epochNanoseconds) != 19:
            return len(epochNanoseconds)
        else:
            integer   = int(epochNanoseconds)
            seconds   = integer / 1e9
            parsed    = datetime.datetime.fromtimestamp(seconds)

            jsonText = requests.get("https://worldtimeapi.org/api/timezone/America/New_York").text
            strLoaded = json.loads(jsonText)
            daylightSavingsTime = strLoaded.get('dst')
            
            if daylightSavingsTime:
                utc = parsed + datetime.timedelta(hours=4)
            else:
                utc = parsed + datetime.timedelta(hours=5)

            if range == "hourToMicroseconds":
                formatted = utc.strftime('%H%M_%S_%f')
            elif range == "monthToSeconds":
                formatted = utc.strftime('%m%d_%H%M_%S')
            else:
                formatted = "help"

            return formatted
    else:
        return "none"

# from scratch_getContractSize.py
# left here for backward compatability but this was moved to fns_misc.py because
# it will now be needed to calculate leverage
# def fn_contractSize(coin):
#     json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()

#     for product in json_phemex["data"]["products"]:
#         if (
#             coin.upper() in product.get("symbol")  and
#             product.get("settleCurrency") == "USD"
#            ):
#             contractSize = product.get("contractSize")
#     return contractSize
