import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
# ~~~~~~~~
select4 = True # signals
select2 = False #order response
select3 = False #both 

thisCoin = "near"
thisTicker = thisCoin.upper() + "USDPERP"

print(__file__)
counter = 1

if select4:
    signal_documents = db.collection("signals") \
        .where('ticker', '==', thisTicker) \
        .order_by('thisTimeBarClose', direction=firestore.Query.DESCENDING) \
        .limit(5) \
        .get()
    for signal_doc in signal_documents:  
        if signal_doc.get("m_sr")[:6] == 'passed':
            # print(f'{signal.id}  \n'            
            #    f'    upper: {signal.get("bandUpper")}\n'
            #    f'    close: {signal.get("close")}\n'
            #    f'    lower: {signal.get("bandLower")}\n'
            #    f'    m_sr : {signal.get("m_sr")}\n'
            #     )
            signal_dict = signal_doc.to_dict()

            # # clientOrderID = sdf if asdf else asdf
            # # order = 
            # thisSLid = signal.id + "_sl"
            # print(thisSLid)
            # oc_SL = db.collection("ordersCreated").document(thisSLid).get()
            # print(oc_SL.to_dict())
            # print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


        
            signal_json = json.dumps(signal_dict, indent = 4, sort_keys=True, default=str) # see SO 11875770 
            print(signal_doc.id)
            print(counter, signal_json)

            counter +=1

