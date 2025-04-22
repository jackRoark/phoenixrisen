all = [{'side': 'short', 'coin': 'MTLUSDT'}, {'side': 'short', 'coin': 'AVAXUSDT'}, {'side': 'short', 'coin': 'JTOUSDT'}, {'side': 'long', 'coin': 'METISUSDT'}] 


last = {'side': 'long', 'coin': 'METISUSDT'}


list_orderDicts = all
dict_lastOrderDict = list_orderDicts[-1]

print(list_orderDicts)
print(dict_lastOrderDict)

new_value = event.data.after.to_dict()

list_orderDicts = [new_value['data']]
dict_lastOrderDict = list_orderDicts[-1]
list_lastOrderDict = [dict_lastOrderDict]


list_orderDicts = [{'side': 'short', 'coin': 'MTLUSDT'}, {'side': 'short', 'coin': 'AVAXUSDT'}, {'side': 'short', 'coin': 'JTOUSDT'}, {'side': 'long', 'coin': 'METISUSDT'}] 