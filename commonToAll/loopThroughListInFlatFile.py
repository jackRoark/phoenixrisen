# from loopThroughFlatFile.py
# this file was left as is (one line with CSVs)
import re
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fn_firestoreInsert import *


f = open('C:/temp/phemex perp usd_be30f.txt')
coinList = f.read().replace('PHEMEX:','').replace('USDPERP','')


longIsOpen        = False            
shortIsOpen       = False             
timeBarCloseUnix  = 0                  
# coin              = "ADA"      
cross21200        = False            
cameFrom          = "initial insert2" 

counter = 1
for coin in coinList.split(','):

    updateResponse = fn_updateCoinStatus(longIsOpen, shortIsOpen, timeBarCloseUnix, coin, cross21200, cameFrom)
    print(coin, updateResponse)
    
    counter += 1