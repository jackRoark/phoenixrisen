import requests

# def getTurnovers(symbols):
base_url = "https://api.phemex.com"
endpoint = "/md/v2/ticker/24hr"
turnovers = {}
symbol_tv = 'BTCUSDT.P'.replace('.P', '')
symbol = symbol_tv.replace('.P', '')


url = f"{base_url}{endpoint}?symbol={symbol}"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    turnover = data['result']['turnoverRv']
    turnovers[symbol] = turnover
else:
    turnovers[symbol] = None  # or you can handle the error differently
turnover_commaSeparatedInt = f"{int(float(turnover)):,}"
print(symbol, turnover_commaSeparatedInt)
