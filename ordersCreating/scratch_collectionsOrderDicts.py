# display each spacetime, with its alerts under it, ie:
#
# 250226_1850 ---[3]--------------------------
# long::ENSUSDT
# long::PROMUSDT
# long::OMUSDT


from google.cloud import firestore
db = firestore.Client()

orderDocuments = db.collection('orderDicts').list_documents()

showSpacetimes = False
for doc_ref in orderDocuments:  
    if str(doc_ref.id)[:4] == '2503': #9filter by month ||||||||||||||||||||||||||||||||||||||||||||||||
    # if str(doc_ref.id)[:5] == '25030': #9filter by week ||||||||||||||||||||||||||||||||||||||||||||||||
    # if str(doc_ref.id)[:6] == '250309': # filter by today ||||||||||||||||||||||||||||||||||||||||||||||||
    # if str(doc_ref.id)[:8] == '250308_2': # filter by chunk ||||||||||||||||||||||||||||||||||||||||||||||||
    # if str(doc_ref.id)[:9] == '250308_22': # filter by hour ||||||||||||||||||||||||||||||||||||||||||||||||
        dict_orders = doc_ref.get().to_dict()
        list_orders = dict_orders['data']
        coin_list   = []
        print(f'\n{doc_ref.id} ---[{len(list_orders)}]--------------------------')
        if showSpacetimes:
            for orderDict in list_orders:
                print(f'{orderDict["side"]}::{orderDict["coin"]}')
                # add to list for bottom to copy-paste later
                coin_list.append(orderDict["coin"])
                
            print(coin_list)


if showSpacetimes:
    dict_acceptingLongsShorts = db.collection('booleans').document('acceptingLongsShorts').get().to_dict()        
    print(f"acceptingLong ::{dict_acceptingLongsShorts['acceptingLong' ]}\n"
        f"acceptingShort::{dict_acceptingLongsShorts['acceptingShort']}"
        )