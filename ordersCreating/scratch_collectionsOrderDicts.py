#region: comments
# display each spacetime, with its alerts under it, ie:
#
# 250226_1850 ---[3]--------------------------
# long::ENSUSDT
# long::PROMUSDT
# long::OMUSDT


from google.cloud import firestore
db = firestore.Client()

orderDocuments = db.collection('orderDicts').list_documents()
list_orderDocs = list(orderDocuments)
filter_prefix = 'nuthinYet' # to print outside of loop afterwards
#endregion
show_spaceTimes   = True #                                             |||||||||||||||||||||||||||||
show_watchlist    = True #                                             |||||||||||||||||||||||||||||
show_coinList     = False #                                             |||||||||||||||||||||||||||||
show_coinSideDict = False #                                             |||||||||||||||||||||||||||||
for doc_ref in list_orderDocs: # was orderDocuments
    # Define the filter prefix and length dynamically (ie 250310_1910)
    filter_prefix = '250404_1304'  # Change this to your desired prefix |||||||||||||||||||||||||||||
    filter_length = len(filter_prefix)  # Automatically calculate the length
    # Apply the filter
    if str(doc_ref.id)[:filter_length] == filter_prefix:
        dict_orders = doc_ref.get().to_dict()
        list_orders = dict_orders['data']
        coin_list   = []
        list_coinSideDict = []
        print(f'\n{doc_ref.id} ---[{len(list_orders)}]--------------------------')
        for orderDict in list_orders:
            if show_spaceTimes:
                print(f'{orderDict["side"]}::{orderDict["coin"]}')
            if show_watchlist or show_coinList:
                coin_list.append(orderDict["coin"])
            if show_coinSideDict: 
                list_coinSideDict.append(orderDict)
        if show_watchlist:
            print(", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in coin_list))
        if show_coinSideDict:
            print(list_coinSideDict)
        if show_coinList:
            print(coin_list)

dict_acceptingLongsShorts = db.collection('booleans').document('acceptingLongsShorts').get().to_dict()        
print(
    f"\n"
    f"filter_prefix ::{filter_prefix}^^^[{len(list_orderDocs)}]^^^^^^^^\n"
    f"acceptingLong ::{dict_acceptingLongsShorts['acceptingLong' ]}\n"
    f"acceptingShort::{dict_acceptingLongsShorts['acceptingShort']}\n"
    )
