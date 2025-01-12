list_of_lists = []
new_list  = ["short", "btcUSDT.P"]
new_list2 = ["long", "dotUSDT.P"]
new_list2 = []
list_of_lists.append(new_list)
list_of_lists.append(new_list2)
# list_of_lists = []
print('list_of_lists::',list_of_lists)

for list_order in list_of_lists:
    # if not list_order: # leverage Python's truthy/falsy evaluation
    #     break
    side, coin = list_order
    print(side, coin)

for list_order in list_of_lists:
    print("what just happened")
    side = list_order[0]
    coin = list_order[1]
    print(side, coin)
    print("what just happened")