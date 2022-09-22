import sys 
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import fn_liveCoins
from fn_firestoreInsert import fn_listOfCoins

coinsCurrent = fn_listOfCoins(forComparingToLive=True)
coinsLive    = fn_liveCoins()

# print("CURRENT CURRENT CURRENT CURRENT CURRENT CURRENT CURRENT CURRENT CURRENT")
# print(coinsCurrent)
# print('LIVE LIVE LIVE LIVE LIVE LIVE LIVE LIVE LIVE LIVE LIVE LIVE LIVE LIVE')
# print(coinsLive)
# quit()

for coinCurrent in coinsCurrent:
    if coinCurrent in coinsLive:
        # print(f'{coinCurrent} is still live')
        pass
    else:
        print(f'{coinCurrent} was not found in coinsLive list!')
for coinLive in coinsLive:
    if coinLive in coinsCurrent:
        # print(f'{coinLive} we already had in status')
        pass
    else:
        print(f'{coinLive} was not found in coinsCurrent list! NEW')