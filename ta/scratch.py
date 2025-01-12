tvSymbol = "PHEMEX:ARBUSDT.P"
print(tvSymbol)
coin = tvSymbol.replace("USDT.P", "").replace("PHEMEX:", "")
print(coin)