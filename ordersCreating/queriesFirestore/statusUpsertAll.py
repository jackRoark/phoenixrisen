# from loopThroughFlatFile.py
# see also scratch_insert_status.py for upserting one or statusByCoin.py for 
# querying
import firebase_admin, json
import re
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fn_firestoreInsert import *


f = open('C:/temp/phemex perp usd_0d19d.txt')
coinList = f.read().replace('PHEMEX:','').replace('USDPERP','')


longIsOpen        = False            
shortIsOpen       = False             
timeBarCloseUnix  = 0                  
cross21200        = False               
cameFrom          = "reset after opposite tb_txsClosedPNL" 

counter = 1
for coin in coinList.split(','):

    updateResponse = fn_updateCoinStatus(longIsOpen, shortIsOpen, timeBarCloseUnix, coin, cross21200, cameFrom)
    print(coin, updateResponse)
    
    counter += 1