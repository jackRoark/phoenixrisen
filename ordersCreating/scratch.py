import json

result ={'bandUpper': '2.2379938757', 'side': 'short', 'thisTimeBarClose': '2022.05.07 13:55:00', 'close': '2.203', 'tf1[5]': '2.172', 'tf2[5]': '2.611', 'bandLower': '2.1680061243', 'ticker': 'SUSHIUSDPERP', 'tf2': '2.611', 'origin': 'tv', 'm_sr': 'passedShort-sr', 'tf1': '2.172'}




print(json.dumps(result, indent=4))