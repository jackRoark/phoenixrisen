# display each spacetime, with its alerts under it, ie:
#
# 250226_1850 ---[3]--------------------------
# long::ENSUSDT
# long::PROMUSDT
# long::OMUSDT


from google.cloud import firestore
db = firestore.Client()

orderDocuments = db.collection('orderDicts').list_documents()

for doc_ref in orderDocuments:  
    if str(doc_ref.id)[:6] == '250226': # filter by today ||||||||||||||||||||||||||||||||||||||||||||||||
        dict_orders = doc_ref.get().to_dict()
        list_orders = dict_orders['data']
        coin_list   = []
        print(f'\n{doc_ref.id} ---[{len(list_orders)}]--------------------------')
        for orderDict in list_orders:
            print(f'{orderDict["side"]}::{orderDict["coin"]}')
            # add to list for bottom to copy-paste later
            coin_list.append(orderDict["coin"])
            
        print(coin_list)
        
