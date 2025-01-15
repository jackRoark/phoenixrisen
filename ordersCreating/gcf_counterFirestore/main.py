# now it's dicts inside of lists
from google.cloud import firestore
db = firestore.Client()

def fn_counterFirestore(request):
    jsonFromTV = request.get_json()

    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  
    timeName        = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]
    tv_side         = jsonFromTV.get("side")  
    tv_ticker       = jsonFromTV.get("ticker")

    dict_new    = {'side': tv_side, 'coin': tv_ticker}
    list_toSend = []

    # counter increment for this list
    counter_ref = db.collection('counters').document(timeName)
    counter_ref.set({'count': firestore.Increment(1)}, merge=True)

    # insert list_new (create if no exist, add either way, ignore if already there)
    doc_ref = db.collection('orderDicts').document(timeName)
    doc_ref.set({'data': firestore.ArrayUnion([dict_new])}, merge=True)

    # counter how many in this list now
    doc = counter_ref.get()
    count = doc.to_dict()['count']

    # only need to get() dict of orders if exactly 7----------------------------
    if count < 7:
        # send nothing, wait
        pass
    elif count == 7:
        # send 7-order dict
        dict_orders = doc_ref.get().to_dict()
        list_toSend = dict_orders['data']
    elif count > 7:
        # send additional single-order dict
        list_toSend = [dict_new]

    # for key, value in ordersDict.items():
    #     print(key, value)

    return list_toSend
