# from scratch_jsonFromUrl.py
# see also jupyter:requests url json
# see also these tags in filenames: phemex constants instruments markets ccxt products
# v2 has gold and seems to have more stuff 6/12/22 6:51P Sunday

import requests
import json
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *

# jsonText = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").text

# # jsonText = json.dumps(jsonText, indent=4)
# # print(jsonText)
# # print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# # nope:
# # textDumped = json.dumps(jsonText, indent=4)
# # print(textDumped)
# # print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# # load string first:
# strLoaded = json.loads(jsonText)
# # print(strLoaded)
# # print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# # ok
# strDumped = json.dumps(strLoaded, indent=4)
# # print(strDumped)

# printed1 = fn_jsonResultsToFile("phemex--exchange-public-cfg-v2-products", strLoaded, sort_keys=False)
# print("printed:: phemex--exchange-public-cfg-v2-products: ", printed1)

# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# quit()
# ==============================================================================================


# but the better way is to use ".json()" and not have to load the string (json.loads):

# jsonText = requests.get("https://api.phemex.com/public/products").json()
# jsonText = requests.get("https://api.phemex.com/public/products-plus").json() -->only irrelevant "timeline" added
jsonText = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()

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
printed2 = fn_jsonResultsToFile("phemex--exchange-public-cfg-v2-products", jsonText, 
                                appendDateSuffix=True, sort_keys=False)
print("printed:: phemex--public-products: ", printed2)
