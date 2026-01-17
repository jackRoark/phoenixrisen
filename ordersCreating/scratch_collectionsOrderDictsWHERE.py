from google.cloud import firestore
db = firestore.Client()
import pprint
import json

ref_orderDicts = db.collection('orderDicts')

start_id = '250821_0841' # |||||||||||||||||||||||||||||||||||||||||||
enddd_id = '' # |||||||||||||||||||||||||||||||||||||||||||
show_len = True
start_doc_ref = ref_orderDicts.document(start_id)
enddd_doc_ref = ref_orderDicts.document(enddd_id)

# this filter nomencalture needs firestore that's in my py 3.11
filtered_orderDicts = (
    ref_orderDicts
    .where(filter=firestore.FieldFilter('__name__', '>=', start_doc_ref))  # Lower bound - use filter keyword
)
if enddd_id:
    filtered_orderDicts = (
        filtered_orderDicts.where(filter=firestore.FieldFilter('__name__', '<=', enddd_doc_ref))  # Upper bound - use filter keyword
    )

# ok, NOW you can stream
filtered_orderDicts = filtered_orderDicts.order_by('__name__').stream()

show_header       = True
show_spaceTimes   = True #  |||||||||||||||||||||||||||
show_watchlist    = True # ||||||||||||||||||||||||||||
show_watchlistMitWinnersFix = False # ||||||||||||||||||||||||||||
show_coinList     = False # ||||||||||||||||||||||||||||
show_coinSideDict = True # ||||||||||||||||||||||||||||
show_divider      = True
counter = 1
if show_divider:
    print('='*72)
for orderDict in filtered_orderDicts:
    # print(counter, orderDict.id)
    counter += 1
    # coin = orderDict.to_dict()['data']['coin']
    # # now gotta loop through data in this doc but let me see the dicts first
    # # print(orderDicts['data'])
    # print(coin)
    list_orders    = orderDict.to_dict().get('data', [])
    len_listOrders = str(len(list_orders))
    coin_list         = []
    list_coinSideDict = []
    timeName = orderDict.id
    if show_header:
        print(f'\n{timeName} ---[{len_listOrders}]----------------------vvvv{counter}')
    for orderDict in list_orders:
        if show_spaceTimes:
            print(f'{orderDict["side"]}:: {orderDict["coin"]}')
        if show_watchlist or show_coinList:
            coin_list.append(orderDict["coin"])
        sideForLabel = orderDict["side"]
        if show_coinSideDict: 
            list_coinSideDict.append(orderDict)
    if show_watchlist:
        justWatchlist = ", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in coin_list)
        # prefixed with timeNames
        print(
            f',###{timeName}--[{len_listOrders}] {sideForLabel}s, {justWatchlist}'
            f'{", ###" + timeName + "-winners, ###" + timeName + "-gotta fix, " if show_watchlistMitWinnersFix else ""}'
        )
    if show_coinList:
        print(coin_list)        
    if show_coinSideDict:
        # print(list_coinSideDict)
        list_coinSideDict_sorted = sorted(list_coinSideDict, key=lambda x: x['coin'])
        # pprint.pprint(list_coinSideDict_sorted)
        # print(json.dumps(list_coinSideDict_sorted, indent=2))
        # compact = [str(d) for d in list_coinSideDict_sorted]
        # pprint.pprint(compact)
        # print('$'*72)
        # for d in list_coinSideDict_sorted:
        #     print(json.dumps(d))
        s = "[\n" + "\n".join(f"  {json.dumps(d)}," for d in list_coinSideDict_sorted) + "\n]"
        print(s)
