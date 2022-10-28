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
# import sys
# sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import *


# signal from TRADINGVIEW~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def fn_firestoreInsert_tv(signalID, jsonFromTv):
    doc_ref = db.collection('signals').document(signalID)
    doc_ref.set(jsonFromTv)

# DEP responses, ie: orderCreate, orderDetail, activeConditional~~~~~~~~~~~~~~~~~
def fn_firestoreInsert_response(jsonFromResponse):
    db.collection('ordersCreated').add(jsonFromResponse)

# errors~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def fn_firestoreInsert_error(comingFrom, signalID, errorMessage):
    doc_ref = db.collection('errors').document()
    doc_ref.set({
                'signalID'       : signalID, 
                'comingFrom'     : comingFrom,
                'errorMessage'   : errorMessage,
                'serverTimestamp': firestore.SERVER_TIMESTAMP
                })
# email then quit after first error
    thisSubject = f'error when creating order at {comingFrom}'
    mailResponse = send_simple_message(thisSubject, errorMessage).text
    print(mailResponse)
    quit()

# response PLUS merge 3 fields (response + signalID, comingFrom, spacetime)
def fn_fi_responsePlusMerge3fields(jsonFromResponse, signalID, comingFrom):
    import datetime
    spacetimeUTC = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')

    doc_ref = db.collection('ordersCreated').document()
    doc_ref.set(jsonFromResponse)
    doc_ref.set({'aa_signalID'     : signalID    }, merge=True)
    doc_ref.set({'aa_comingFrom'   : comingFrom  }, merge=True)
    doc_ref.set({'aa_spacetimeUTC' : spacetimeUTC}, merge=True)
    
# upsert coin status coming from either orderCreate or cross21200
# not using with rsi3atr3
def fn_updateCoinStatus(longIsOpen, shortIsOpen, timeBarCloseUnix, coin, cross21200, cameFrom):
    doc_ref = db.collection('status').document(coin)
    doc_ref.set({'longIsOpen'       : longIsOpen                }, merge=True)
    doc_ref.set({'shortIsOpen'      : shortIsOpen               }, merge=True)
    doc_ref.set({'timeBarCloseUnix' : timeBarCloseUnix          }, merge=True)

    doc_ref.set({'cross21200'       : cross21200                }, merge=True)
    doc_ref.set({'cameFrom'         : cameFrom                  }, merge=True)

    doc_ref.set({'serverTimestamp'  : firestore.SERVER_TIMESTAMP}, merge=True)
    successMessage={'coin':coin,'longIsOpen':longIsOpen,'shortIsOpen':shortIsOpen,'timeBarCloseUnix':timeBarCloseUnix,'cross21200':cross21200,'cameFrom':cameFrom,'serverTimestamp':firestore.SERVER_TIMESTAMP}
    return successMessage

# get longIsOpen or shortIsOpen, see scratch_getSingle.py
def fn_thisSideOpen(side, coin):
    thisBoolText = db.collection("status").document(coin).get().to_dict().get(side)
    # if thisBoolText == 'true':
    #     thsiBool = True
    # elif thisBoolText == 'false':
    #     thisBool = False
    # else:
    #     thisBool = "error: neither true nor false"
    # see SO 21732123
    # this was already a bool, just lowercase
    
    # return thisBool
    return thisBoolText

# for postgres tb_ohlcv
def fn_listOfCoins(returnThisMany=129, forComparingToLive=False):
    doc_ref = db.collection('status') \
    .order_by('serverTimestamp', direction=firestore.Query.DESCENDING) \
    .limit(150) \
    .get()

    list_coinsForPostgres = []
    cutThisManyFromTheBack = len(list_coinsForPostgres) - returnThisMany

    for doc in doc_ref:  
        # turn document snapshot into dict:
        this_coin    = doc.id
        if forComparingToLive and (
            this_coin[0:2] == '10'
            or
            this_coin[0:3] == 'BTC'):
            this_coin = 'u' + this_coin
        list_coinsForPostgres.append(this_coin)

    return list_coinsForPostgres[:-cutThisManyFromTheBack]
    
# asfd = fn_listOfCoins(returnThisMany=129, forComparingToLive=True)
# print(asfd)
# print(len(asfd))
# get live instead using tickers?