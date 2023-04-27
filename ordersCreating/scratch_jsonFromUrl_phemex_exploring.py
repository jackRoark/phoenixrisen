# see also jupyter:requests url json
import requests
import json

# but the better way is to use ".json()" and not have to load the string (json.loads):
# jsonText = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").text
jsonJson = requests.get("https://api.phemex.com/public/products").json()

# jsonTextDumped = json.dumps(jsonText, indent=4)
# 
# print('type(jsonText):::'      , type(jsonText))
# print('type(jsonJson):::'      , type(jsonJson))
# print('type(jsonTextDumped):::', type(jsonTextDumped))
# quit()
jsonDict = jsonJson
counter = 1
for firstLevelKey in jsonDict:
    print(firstLevelKey, type(jsonDict[firstLevelKey]))
    # you couldn't iterate hrough an int or str, etc!
    if type(jsonDict[firstLevelKey]) is dict:
        # print(jsonDict[firstLevelKey].keys())
        for key in jsonDict[firstLevelKey].keys():
            print('--->', key)
    else:
        print()

# print('-----------')
# for key in jsonDict['data'].keys():
#     print(key)