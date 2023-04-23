import json

with open('D:\_\gitRepos\phoenixRisen\jsonReturned\markets_kucoinfutures_230421_0926.json') as f:
    jsonFileData = f.read()
# this is just the str of text in the file    
# print("jsonFileData:::" , type(jsonFileData ), jsonFileData ,'\nvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')

# this is the str (text of file) "loaded", so now it's a dict or a list (depending on whether it's wrapped in brackets)
strL__json_kf = json.loads(jsonFileData)
# print("strL__json_kf:::", type(strL__json_kf), strL__json_kf,'\nvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')

# this is just adds line breaks and indent spaces to the str (works with dumps, not loads)
strD__json_kf = json.dumps(jsonFileData, indent=4)
# print('strD__json_kf:::', type(strD__json_kf), strD__json_kf,'\nvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')

# first-level keys of a dict (doesn't work on list)
# print('keys of strL__json_kf:::', type(strD__json_kf), strL__json_kf.keys())
# quit()


## # for dict (make sure data is DICT *********************************************
## print('type::', type(strL__json_kf), 'len::', len(strL__json_kf))
## counter = 1
## # loop through the top-level keys in the dict
## for symbol_ccxt in strL__json_kf:
##     # print(symbol_ccxt)
##     # start from root to get to id; the each is your index
##     # print(strL__json_kf[symbol_ccxt]['id'])
##     # print(strL__json_kf[symbol_ccxt].get('id'))
##     if strL__json_kf[symbol_ccxt].get('id')[-5:] != 'USDTM':
##         print(strL__json_kf[symbol_ccxt]['id'])
##         print(strL__json_kf[symbol_ccxt]['info']['turnoverOf24h'])
##     counter += 1
## quit()

# for list (make sure data is LIST *********************************************
print('type::', type(strL__json_kf), 'len::', len(strL__json_kf))
counter = 1
# loop throu dicts in this list (there's only one dict (but inside are all the symbol dicts))
for dict_symbolsBUNCH in strL__json_kf:
    # then loop through each dict in the dicts bunch
    for oneSymbolDict in dict_symbolsBUNCH:
       # start from root to get to id; the each is your index
        print(oneSymbolDict, dict_symbolsBUNCH[oneSymbolDict]['id'])
    counter += 1
print('-----')
for dict_symbolsBUNCH in strL__json_kf:
    counterB = 1
    for oneSymbolDict in dict_symbolsBUNCH:
        if dict_symbolsBUNCH[oneSymbolDict]['id'][-5:] == 'USDTM':
            print(counterB, oneSymbolDict, dict_symbolsBUNCH[oneSymbolDict]['id'])
                # printget('symbol')
                # print(id)
            counterB += 1    