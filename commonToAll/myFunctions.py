import datetime
# import ccxt
import json
import re

# from supertrend-bot2/morePhemexOrderStuff/writeVariableValueOrJsonToFile.py
def fn_jsonResultsToFile(name, theData, inboundIsJSON=True, appendDateSuffix=True, sort_keys=True):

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
    thisFileName  = thisDirectory + name + spacetime + ext
    # inboundIsJSON = True

    # from _ttps://stackoverflow.com/questions/12309269/how-do-i-write-json-data-to-a-file
    with open(thisFileName, 'w', encoding='utf-8') as f:
        if inboundIsJSON:
            json.dump(theData, f, ensure_ascii=False, indent=4, sort_keys=sort_keys)
        else:
            f.write(theData)
    return thisFileName



# in file calling this, insert:


# import sys
# sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
# from myFunctions import *