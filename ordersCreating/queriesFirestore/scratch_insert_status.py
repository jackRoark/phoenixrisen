# see also statusUpsertAll.py for upserting all or statusByCoin.py for querying
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fn_firestoreInsert import *

longIsOpen        = False            
shortIsOpen       = False             
timeBarCloseUnix  = 1              
coin              = "ETH"    #uppercase  
cross21200        = False            
cameFrom          = "reset it after using it as a test"          

updateResponse = fn_updateCoinStatus(longIsOpen, shortIsOpen, timeBarCloseUnix, coin, cross21200, cameFrom)
# ^^ serverTimestamp is also updated in the fn ^^

print(updateResponse)


# 1 {
#     "longIsOpen": true,
#     "timeBarCloseUnix": 1655967900001,
#     "shortIsOpen": true,
#     "cameFrom": "orderCreate",
#     "cross21200": true,
#     "serverTimestamp": "2022-06-27 10:20:24.747000+00:00"
# }

