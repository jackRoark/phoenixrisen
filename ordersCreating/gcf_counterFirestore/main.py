from google.cloud import firestore
db = firestore.Client()

def fn_counterFirestore(request):
    jsonFromTV = request.get_json()

    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  
    timeName        = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]
    tv_side         = jsonFromTV.get("side")  
    tv_ticker       = jsonFromTV.get("ticker")

    # bucketName      = 'bn-counter-txt-files'
    # fileNameCoins   = 'coins_' + timeName + '.txt'

    # storageClient   = storage.Client()
    # bucketObj       = storageClient.bucket(bucketName)
    # blobObj_coins   = bucketObj.blob(fileNameCoins)

    list_new = [tv_side, tv_ticker]
    list_orders = []
    preLen = 0

    # counter + 1
    counter_ref = db.collection('counters').document(timeName)
    counter_ref.set({'count': firestore.Increment(1)}, merge=True)
    # counter how many
    doc = counter_ref.get()
    count = doc.to_dict()['count']

    # insert list_new




    return str(count)
