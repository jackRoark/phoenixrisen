dict_new = {'data': [{'coin': 'CETUSUSDT', 'side': 'short'}, {'coin': 'SUIUSDT', 'side': 'short'}]}
dict_old = {'data': [{'coin': 'CETUSUSDT', 'side': 'short'}]}

print(len(dict_new['data']))


new_dicts = [item for item in dict_new['data'] if item not in dict_old['data']]

list_toSend =[dict_coinSide for dict_coinSide in dict_new['data'] if dict_coinSide not in dict_old['data']]

print(list_toSend)