import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fn_firestoreInsert import *

longIsOpen        = True            
shortIsOpen       = True             
timeBarCloseUnix  = 1                  
coin              = "KNC"      
cross21200        = False            
cameFrom          = "resetting after testing via insomnia"          

updateResponse = fn_updateCoinStatus(longIsOpen, shortIsOpen, timeBarCloseUnix, coin, cross21200, cameFrom)

print(updateResponse)


# 1 {
#     "longIsOpen": true,
#     "timeBarCloseUnix": 1655967900001,
#     "shortIsOpen": true,
#     "cameFrom": "orderCreate",
#     "cross21200": true,
#     "serverTimestamp": "2022-06-27 10:20:24.747000+00:00"
# }

