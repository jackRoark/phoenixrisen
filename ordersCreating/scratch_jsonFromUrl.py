# see also jupyter:requests url json

import requests
import json
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *

jsonText = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").text

# jsonText = json.dumps(jsonText, indent=4)
# print(jsonText)
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# nope:
textDumped = json.dumps(jsonText, indent=4)
print(type(textDumped))

# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# load string first:
strLoaded = json.loads(jsonText)
print(type(strLoaded))
# print(strLoaded)
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# ok
strDumped = json.dumps(strLoaded, indent=4)
print(type(strDumped))
quit()
# print(strDumped)

printed1 = fn_jsonResultsToFile("phemex--exchange-public-cfg-v2-products", strLoaded, sort_keys=False)
print("phemex--exchange-public-cfg-v2-products: ", printed1)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# ==============================================================================================


# but the better way is to use ".json()" and not have to load the string (json.loads):

jsonText = requests.get("https://api.phemex.com/public/products").json()

# jsonText = json.dumps(jsonText, indent=4)
# print(jsonText)
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# nope:
# textDumped = json.dumps(jsonText, indent=4)
# print(textDumped)
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# load string first:
# strLoaded = json.loads(jsonText)
# print(strLoaded)
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# ok
# strDumped = json.dumps(strLoaded, indent=4)
# print(strDumped)
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# ==============================================================================================


# then if you want to print it to file (saving a local version)# 
# use the pre-formatted one since the function does it
printed2 = fn_jsonResultsToFile("phemex--public-products", jsonText, sort_keys=False)
print("phemex--public-products: ", printed2)
