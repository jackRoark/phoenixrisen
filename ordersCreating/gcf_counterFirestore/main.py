from google.cloud import firestore
db = firestore.Client()

def fn_counterFirestore(request):
    jsonFromTV = request.get_json()

    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  
    timeName        = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]
    tv_side         = jsonFromTV.get("side")  
    tv_ticker       = jsonFromTV.get("ticker")

    list_new = [tv_side, tv_ticker]

    # counter increment for this list
    counter_ref = db.collection('counters').document(timeName)
    counter_ref.set({'count': firestore.Increment(1)}, merge=True)
    # counter how many in this list
    doc = counter_ref.get()
    count = doc.to_dict()['count']

    # insert list_new (create if no exist, add either way, ignore if already there)
    doc_ref = db.collection('orderDicts').document(timeName)
    doc_ref.set({'data': firestore.ArrayUnion([{'side': tv_side, 'coin': tv_ticker}])}, merge=True)


    return f'{str(count)} {tv_side} {tv_ticker}'
