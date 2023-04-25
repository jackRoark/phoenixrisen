import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import *

# phemex -----------------------------------------------------------------------
# get live ones or the ones in tb_ohlcv?-->get live ones for now
list_coin_phemexUSD = fn_liveSymbols(True)
# print("list_coin_phemexUSD len", len(list_coin_phemexUSD))
# print("list_coin_phemexUSD    ",     list_coin_phemexUSD)

# now kucoinfutures ------------------------------------------------------------
kucoinfuturesEndpoint = "https://api-futures.kucoin.com/api/v1/contracts/active"
json_kucoinfutures = requests.get(kucoinfuturesEndpoint).json()
list_coin_kucoinfuturesUSDT = []
counter = 1
for product in json_kucoinfutures["data"]:
    if product.get('symbol')[-5:] == 'USDTM':
        thisCoin_kucoinfuturesUSDT = product.get('symbol').replace('USDTM', '')
        # print(counter, product.get('symbol'), thisCoin_kucoinfuturesUSDT)
        list_coin_kucoinfuturesUSDT.append(thisCoin_kucoinfuturesUSDT)
        counter += 1
# print('list_coin_kucoinfuturesUSDT__LEN:::', len(list_coin_kucoinfuturesUSDT))
# print('list_coin_kucoinfuturesUSDT:::', list_coin_kucoinfuturesUSDT)

# inner join of two above ------------------------------------------------------
list_phemexJOINkucoin = [coin for coin in list_coin_phemexUSD if coin in list_coin_kucoinfuturesUSDT]
# print('list_phemexJOINkucoin__LEN:::', len(list_phemexJOINkucoin))
# print('list_phemexJOINkucoin:::', list_phemexJOINkucoin)






# list_turnovANDvolat                       = [coin for coin in list_volatility_GT3p6 if coin in     list_24hTurnover_GT1M]
# list_dataComplete_butNotIn_turnovAndVolat = [coin for coin in list_dataComplete     if coin not in list_turnovANDvolat]
# list_turnovANDvolat_butNotIn_dataComplete = [coin for coin in list_turnovANDvolat   if coin not in list_dataComplete]




