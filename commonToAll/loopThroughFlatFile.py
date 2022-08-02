# loopThroughFlatFile (see also (better): loopThroughListInFlatFile.py)
# this file was find/replaced comma with new line character, so each line has a '\n'
# so you can use readlines()
import re
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fn_firestoreInsert import *


with open('C:/temp/phemex perp usd_be30f.txt') as f:
    # jsonFileData = f.read()
    theseLines = f.readlines() 

    longIsOpen        = False            
    shortIsOpen       = False             
    timeBarCloseUnix  = 0                  
    # coin              = "ADA"      
    cross21200        = False            
    cameFrom          = "initial insert"   

    counter = 1
    for thisLine in theseLines:

        coin = re.sub('\n', '', thisLine).replace('PHEMEX:','').replace('USDPERP','')
        
        updateResponse = fn_updateCoinStatus(longIsOpen, shortIsOpen, timeBarCloseUnix, coin, cross21200, cameFrom)
        print(updateResponse)
    
        counter += 1