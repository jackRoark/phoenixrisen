# this was hard copied from groupDate_numBars.pgsql
list_dataComplete = ['100000SHIB', '1000DENT', '1000LEVER', '1000SPELL', '100ANKR', '100IOST', '100JASMY', '100SLP', '100VET', '100XEM', '1INCH', 'AAVE', 'ADA', 'AGLD', 'ALGO', 'ALPHA', 'APE', 'APT', 'AR', 'AUDIO', 'AVAX', 'AXS', 'BAL', 'BCH', 'BNB', 'BTC', 'C98', 'CELO', 'CHR', 'CHZ', 'COMP', 'COTI', 'CRV', 'CVX', 'DASH', 'DODO', 'DOGE', 'DOT', 'DYDX', 'EGLD', 'ENS', 'EOS', 'ETC', 'ETH', 'FIL', 'FLOW', 'FOOTBALL', 'FTM', 'GLMR', 'GMX', 'GOLD', 'GRT', 'GTC', 'HNT', 'IMX', 'KAVA', 'KNC', 'KSM', 'LDO', 'LINK', 'LPT', 'LRC', 'LTC', 'MANA', 'MASK', 'MATIC', 'MKR', 'MOVR', 'MTL', 'NEAR', 'NEO', 'OCEAN', 'OMG', 'ONE', 'ONT', 'OP', 'PAXG', 'QNT', 'QTUM', 'REN', 'RUNE', 'SAND', 'SOL', 'SUSHI', 'SXP', 'THETA', 'TRX', 'UNI', 'WAVES', 'WOO']

list_24hTurnover_GT1M = ['BTC','ETH','XRP','LINK','MANA','DOGE','LTC','SOL','BNB','CRV','ADA','100000SHIB','TRX','AUDIO','ZIL','AVAX','XTZ','LRC','NEO','MTL','ALPHA','SUSHI','100VET','DYDX','DOT','CHZ','WAVES','FIL','SAND','EOS','QNT','RUNE','AXS','KAVA','APT','ETC','THETA','IMX','OP','MATIC','CVX','LDO','APE','FLOW','FTM','COMP','CHR','100JASMY','UNI','100XEM','OCEAN','1000DENT','QTUM','ENS','AR','BAL','ALGO', 'ONE','NEAR','EGLD','GRT','ZEC','BCH','XMR','AAVE']

list_volatility_GT3p6 = ['KSM','AAVE','ALPHA','IMX','MANA','SAND','CRV','AR','AVAX','FTM','KAVA','FIL','THETA','YGG','COMP','MTL','ZIL','LDO','XTZ','CVX','DYDX','GRT','WAVES','CHR','AXS','LTC','SOL','100JASMY','SUSHI','LRC','100000SHIB','MATIC','EGLD','NEAR','ZEC','APE','ONE','BAL','1000DENT','LINK','ETH','DOGE','ADA','ALGO','CHZ','100VET','ETC','BTC','AUDIO','XRP','NEO','RUNE','BNB','BCH','EOS','TRX']

# inner join of two above
list_turnovANDvolat                       = [coin for coin in list_volatility_GT3p6 if coin in     list_24hTurnover_GT1M]
list_dataComplete_butNotIn_turnovAndVolat = [coin for coin in list_dataComplete     if coin not in list_turnovANDvolat]
list_turnovANDvolat_butNotIn_dataComplete = [coin for coin in list_turnovANDvolat   if coin not in list_dataComplete]

print("list_dataComplete    ", len(list_dataComplete    ))
print("list_24hTurnover_GT1M", len(list_24hTurnover_GT1M))
print("list_volatility_GT3p6", len(list_volatility_GT3p6))
print("list_turnovANDvolat  ", len(list_turnovANDvolat  ))
print("list_dataComplete_butNotIn_turnovAndVolat  ", len(list_dataComplete_butNotIn_turnovAndVolat  ))
print("list_turnovANDvolat_butNotIn_dataComplete  ", len(list_turnovANDvolat_butNotIn_dataComplete  ))
print("list_turnovANDvolat_butNotIn_dataComplete", list_turnovANDvolat_butNotIn_dataComplete)

# first it's only the coins that have all data for said dates list_dataComplete
# then those coins have to exist in list_turnovANDvolat
# now why are there coins in list_turnovANDvolat but not in list_dataComplete?--> because they hadn't completed yet. all set now.