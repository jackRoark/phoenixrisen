from google.cloud import firestore

db = firestore.Client()

# collection  = "ordesDicts"
# document    = the orderDicts, ie 200117_2100
# field       = orderDict ie {'side': 'asdf', 'coin': 'qwre'}

orderDocuments = db.collection('orderDicts').list_documents()
# print(orderDocuments)

# for orderDicts in orderDocuments:
#     for orderDict in orderDicts.get().to_dict():
#         print(orderDict.get('side'))

    # doc_ref = db.collection('orderDicts').document('250112_1100')
    # this_ordersDict = doc_ref.get().to_dict()
    # list_ordersDict = this_ordersDict['data']
    # print(list_ordersDict)
    # print(orderDicts.id)

# display orderDicts document (yymmss_hhmm) and qty of signals inside (coin,side)
for doc_ref in orderDocuments:  
    print(doc_ref.id, '------------------------------')
    dict_orders = doc_ref.get().to_dict()
    list_orders = dict_orders['data']
    # print(dict_orders)
    print(len(list_orders))
    # for orderDict in list_orders:
        # tv_side = orderDict["side"]
        # coin    = orderDict["coin"]  
        # print(f'side::{tv_side}, coin::{coin}')
