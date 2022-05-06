
def coinFromTicker(ticker):
    coin = ticker.replace("USDPERP", "")
    return coin



ticker = "DOTUSDPERP"

print(coinFromTicker(ticker))