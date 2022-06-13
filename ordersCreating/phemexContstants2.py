# let's see the difference between 
# h-ttps://api.phemex.com/public/products
# h-ttps://api.phemex.com/exchange/public/cfg/v2/products

# they seem to be the same except for some minor empty stuff at the top:
        # "currencyMap": {},
        # "currencyIntMap": {},
# -->actually, see phemexInstruments.json and
# scratch_jsonFromUrl.py
# no, see "print phemex products json symbols to file.py"

import requests
import json

jsonText = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").text

# jsonText = json.dumps(jsonText, indent=4)
# print(jsonText)
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# nope:
# textDumped = json.dumps(jsonText, indent=4)
# print(textDumped)
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# load string first:
strLoaded = json.loads(jsonText)
# print(strLoaded)
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# ok
strDumped = json.dumps(strLoaded, indent=4)
print(strDumped)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
