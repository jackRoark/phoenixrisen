# insert json from: 
#   signal         : coming from tv  
#   orderResponseSL: coming from ccxt
#   orderResponseTP: coming from ccxt
#   error          : coming from ccxt (and/or phemex via ccxt)
#                       first error if any, then
#   trend:         : coming from signal (trend trend direction here? or query past few)
#   status         : coming from order status update
#                       status,  etc
#                       then status when updated
# function_firestoreInsert_
# fn_fi_
# 
# firebase credentials when on live vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# Initialize on Google Cloud Platform
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
# Use the application default credentials
cred = credentials.ApplicationDefault()
firebase_admin.initialize_app(cred, {
  'projectId': "pid--mothers-day",
})
db = firestore.client()
a = "allesKlar"

# signal from TRADINGVIEW~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def fn_firestoreInsert_tv(signalID, jsonFromTv):
    doc_ref = db.collection('signals').document(signalID)
    doc_ref.set(jsonFromTv)

# responses, ie: orderCreate, orderDetail, activeConditional~~~~~~~~~~~~~~~~~
def fn_firestoreInsert_response(jsonFromResponse):
    db.collection('ordersCreated').add(jsonFromResponse)

# errors~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def fn_firestoreInsert_error(comingFrom, signalID, errorMessage):
    doc_ref = db.collection('errors').document()
    doc_ref.set({'signalID'       : signalID, 
                'comingFrom'     : comingFrom,
                'errorMessage'   : errorMessage,
                'serverTimestamp': firestore.SERVER_TIMESTAMP
                })

# stop ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~    
def fn_firestoreInsert_merge3fields(orderID, clientOrderID):
        # where orderID = thisSTopOrderID
        a = a

# response PLUS merge 3 fields (response + signalID, comingFrom, spacetime)
def fn_fi_responsePlusMerge3fields(jsonFromResponse, signalID, comingFrom):
    import datetime
    spacetimeUTC = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')

    doc_ref = db.collection('ordersCreated').document()
    doc_ref.set(jsonFromResponse)

    doc_ref.set({'aa_signalID'     : signalID    }, merge=True)
    doc_ref.set({'aa_comingFrom'   : comingFrom  }, merge=True)
    doc_ref.set({'aa_spacetimeUTC' : spacetimeUTC}, merge=True)
