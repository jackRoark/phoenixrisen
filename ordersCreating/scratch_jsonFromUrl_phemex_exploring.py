# get the whole structure of the two phemex products jsonJson
import requests
import json

# jsonJson = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
jsonJson = requests.get("https://api.phemex.com/public/products").json()

# jsonTextDumped = json.dumps(jsonText, indent=4)
# 
# print('type(jsonText):::'      , type(jsonText))
# print('type(jsonJson):::'      , type(jsonJson))
# print('type(jsonTextDumped):::', type(jsonTextDumped))
# quit()
# jsonDict = jsonJson
# counter = 1
# for firstLevelKey in jsonDict:
#     print(firstLevelKey, type(jsonDict[firstLevelKey]))
#     # you couldn't iterate through an int or str, etc!
#     if type(jsonDict[firstLevelKey]) is dict:
#         # print(jsonDict[firstLevelKey].keys())
#         for key in jsonDict[firstLevelKey].keys():
#             print('    ', key, type(jsonDict[firstLevelKey][key]))
#             if type(jsonDict[firstLevelKey][key]) == list:
#                 for key3 in jsonDict[firstLevelKey][key][0].keys():
#                     print('        ', key3, type(jsonDict[firstLevelKey][key][0][key3]))
#                     if type(jsonDict[firstLevelKey][key][0][key3]) == list:
#                         if type(jsonDict[firstLevelKey][key][0][key3][0]) == dict:


#                             for key4 in jsonDict[firstLevelKey][key][0][key3][0].keys():
#                                 print('            ', key4, type(jsonDict[firstLevelKey][key][0][key3][0][key4]))
#                                 # print('--@@@@-->', key4, jsonDict[firstLevelKey][key][0][key3][0][key4], type(jsonDict[firstLevelKey][key][0][key3][0][key4]))

                        
#                         else:
#                         #     for key4 in jsonDict[firstLevelKey][key][0][key3][0]:
#                         #         print('            ', key4)
#                             print('            ', jsonDict[firstLevelKey][key][0][key3], type(jsonDict[firstLevelKey][key][0][key3][0]))
#     else:
#         print('--->', jsonDict[firstLevelKey])
    

    #     if type(jsonDict[firstLevelKey]) is dict:
    #     # print(jsonDict[firstLevelKey].keys())
    #     for key in jsonDict[firstLevelKey].keys():
    #         print('--->', key)
    # else:
    #     print('--->', jsonDict[firstLevelKey])
# get the whole structure of the two phemex products jsonJson
import requests
import json

# jsonJson = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
jsonJson = requests.get("https://api.phemex.com/public/products").json()

# jsonTextDumped = json.dumps(jsonText, indent=4)
# 
# print('type(jsonText):::'      , type(jsonText))
# print('type(jsonJson):::'      , type(jsonJson))
# print('type(jsonTextDumped):::', type(jsonTextDumped))
# quit()
jsonDict = jsonJson
counter = 1
# for firstLevelKey in jsonDict:
#     print(firstLevelKey, type(jsonDict[firstLevelKey]))
#     # you couldn't iterate through an int or str, etc!
#     if type(jsonDict[firstLevelKey]) is dict:
#         # print(jsonDict[firstLevelKey].keys())
#         for key in jsonDict[firstLevelKey].keys():
#             print('    ', key, type(jsonDict[firstLevelKey][key]))
#             if type(jsonDict[firstLevelKey][key]) == list:
#                 for key3 in jsonDict[firstLevelKey][key][0].keys():
#                     print('        ', key3, type(jsonDict[firstLevelKey][key][0][key3]))
#                     if type(jsonDict[firstLevelKey][key][0][key3]) == list:
#                         if type(jsonDict[firstLevelKey][key][0][key3][0]) == dict:


#                             for key4 in jsonDict[firstLevelKey][key][0][key3][0].keys():
#                                 print('            ', key4, type(jsonDict[firstLevelKey][key][0][key3][0][key4]))
#                                 # print('--@@@@-->', key4, jsonDict[firstLevelKey][key][0][key3][0][key4], type(jsonDict[firstLevelKey][key][0][key3][0][key4]))

                        
#                         else:
#                         #     for key4 in jsonDict[firstLevelKey][key][0][key3][0]:
#                         #         print('            ', key4)
#                             print('            ', jsonDict[firstLevelKey][key][0][key3], type(jsonDict[firstLevelKey][key][0][key3][0]))
#     else:
#         print('--->', jsonDict[firstLevelKey])
    

    #     if type(jsonDict[firstLevelKey]) is dict:
    #     # print(jsonDict[firstLevelKey].keys())
    #     for key in jsonDict[firstLevelKey].keys():
    #         print('--->', key)
    # else:
    #     print('--->', jsonDict[firstLevelKey])
for symbol in jsonDict['data']['perpProductsV2']:
    # print(jsonDict['data']['products']['symbol'][symbol])
    print(counter, symbol['symbol'])
    counter += 1

