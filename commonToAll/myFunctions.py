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

# convert to/from epoch/iso-----(from time.py)----------------------------------
# spacetime can be iso like this: "2024-01-14 00:00:00", "2024-01-14" or epoch
# like this: 1705074013260 [13], 1704284194646048267 [19]
def fn_epochIso(spacetime):
    str_spacetime = str(spacetime)
    # from either iso to epoch
    if str_spacetime[4] == '-':
        result = int(datetime.datetime.fromisoformat(spacetime).timestamp()* 1e3)
    elif len(str_spacetime) == 13:
        return datetime.datetime.fromtimestamp(spacetime/ 1e3)
    elif len(str_spacetime) == 19:
        return datetime.datetime.fromtimestamp(spacetime/ 1e9)
    return result
# print(fn_epochIso(1705288861523793481))
# print(fn_epochIso(1705525528289))
# print(fn_epochIso('2024-01-10 23:59:15'))
# print(fn_epochIso(1705528758340614389))
# print(fn_epochIso(1705528810701733765))
print(fn_epochIso(1706899756218))
# 2/02/24 10:43A Friday
# 2/02/24 10:43A Friday
# # 2024-01-27 02:55:00
#     batch start:2024.01.30 19:15:00.000000 (1706642100 -       )
#     batch end  :2024.02.02 15:09:43.000000 (1706886583 = 244483)
#     url        :https://api.phemex.com/exchange/public/md/v2/kline/list?symbol=FLMUSDT&from=1706642100&to=1706886583&resolution=300
#     howManyKlines:815 returned in response
#     waiting 2s, then next try will be (if whileLoop_startDateSeconds < whileLoop_endDateSecon

print(fn_epochIso(1706916900 * 1000))
print(fn_epochIso(1706917500 * 1000))
print(fn_epochIso(1706918100 * 1000))
print(fn_epochIso(1706918700 * 1000))