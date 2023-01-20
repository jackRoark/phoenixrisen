# from h-ttps://phemex.com/markets?tabType=Contract
# see "regex for phemex coin list.re"
list_24hTurnover_GT1M = ['BTC','ETH','XRP','LINK','MANA','DOGE','LTC','SOL','BNB','CRV','ADA','100000SHIB','TRX','AUDIO','ZIL','AVAX','XTZ','LRC','NEO','MTL','ALPHA','SUSHI','100VET','DYDX','DOT','CHZ','WAVES','FIL','SAND','EOS','QNT','RUNE','AXS','KAVA','APT','ETC','THETA','IMX','OP','MATIC','CVX','LDO','APE','FLOW','FTM','COMP','CHR','100JASMY','UNI','100XEM','OCEAN','1000DENT','QTUM','ENS','AR','BAL','ALGO', 'ONE','NEAR','EGLD','GRT','ZEC','BCH','XMR','AAVE']

# from crypto pairs screener
list_volatility_GT3p6 = ['KSM','AAVE','ALPHA','IMX','MANA','SAND','CRV','AR','AVAX','FTM','KAVA','FIL','THETA','YGG','COMP','MTL','ZIL','LDO','XTZ','CVX','DYDX','GRT','WAVES','CHR','AXS','LTC','SOL','100JASMY','SUSHI','LRC','100000SHIB','MATIC','EGLD','NEAR','ZEC','APE','ONE','BAL','1000DENT','LINK','ETH','DOGE','ADA','ALGO','CHZ','100VET','ETC','BTC','AUDIO','XRP','NEO','RUNE','BNB','BCH','EOS','TRX']

list_onlyInVolume     = list(set(list_24hTurnover_GT1M) - set(list_volatility_GT3p6))
list_onlyInVolatility = list(set(list_volatility_GT3p6) - set(list_24hTurnover_GT1M))

print("list_onlyInVolume    ", list_onlyInVolume    )
print("list_onlyInVolatility", list_onlyInVolatility)