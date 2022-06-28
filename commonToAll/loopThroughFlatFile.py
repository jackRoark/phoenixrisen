# loopThroughFlatFile
# each line has a new line character ('\n), so...
import re
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fn_firestoreInsert import *

with open('D:/_/gitRepos/phoenixRisen/commonToAll/phemexInTV_220628.txt') as f:
    # jsonFileData = f.read()
    theseLines = f.readlines() 

    longIsOpen        = False            
    shortIsOpen       = False             
    timeBarCloseUnix  = 0                  
    # coin              = "ADA"      
    cross21200        = False            
    cameFrom          = "initial insert"   

    for thisLine in theseLines:
        coin = re.sub('\n', '', thisLine).replace('PHEMEX:','').replace('USDPERP','')
        updateResponse = fn_updateCoinStatus(longIsOpen, shortIsOpen, timeBarCloseUnix, coin, cross21200, cameFrom)

        print(updateResponse)