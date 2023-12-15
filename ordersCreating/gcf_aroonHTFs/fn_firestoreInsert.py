# replacing the 3 currently used firestore fns with deta
# only replacing the guts of each function
from deta import Deta
deta_key = 'b0n7uuyvvbm_z4QpgunMesciTceqAcyBX3eW47NwWVBK'
deta = Deta(deta_key)
db_signals       = deta.Base("db_signals")
db_ordersCreated = deta.Base("db_ordersCreated")
db_errors        = deta.Base("db_errors")
from fns_misc import *
import datetime

# signal from TRADINGVIEW ALERT~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def fn_firestoreInsert_tv(signalID, jsonFromTV):
    # doc_ref = db.collection('signals').document(signalID)
    # doc_ref.set(jsonFromTv)
    keyAndJson = {"key": signalID, "jsonFromTV": jsonFromTV}
    putResponse_signals = db_signals.put(keyAndJson)
    return putResponse_signals

# response PLUS merge 3 fields (response + signalID, comingFrom, spacetime)
def fn_fi_responsePlusMerge3fields(jsonFromResponse, signalID, comingFrom):
    spacetimeUTC = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')
    # doc_ref = db.collection('ordersCreated').document()
    # doc_ref.set(jsonFromResponse)
    # doc_ref.set({'aa_signalID'     : signalID    }, merge=True)
    # doc_ref.set({'aa_comingFrom'   : comingFrom  }, merge=True)
    # doc_ref.set({'aa_spacetimeUTC' : spacetimeUTC}, merge=True)
    responsePLUSmerge3 = {
                          "jsonFromResponse": jsonFromResponse, 
                          "aa_signalID"     : signalID, 
                          "aa_comingFrom"   : comingFrom,
                          "aa_spacetimeUTC" : spacetimeUTC
                        }       
    # putResponse = responsePLUSmerge3
    putResponse_ordersCreated = db_ordersCreated.put(responsePLUSmerge3)
    return putResponse_ordersCreated
# print("fn_fi_responsePlusMerge3fields:::", fn_fi_responsePlusMerge3fields({
#                                                                         "name": "Brietta",
#                                                                         "age": 26,
#                                                                         "country": "Luxembourg"}, "ETH_230408_160259", "the future"))

# errors~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def fn_firestoreInsert_error(comingFrom, signalID, errorMessage):
    # doc_ref = db.collection('errors').document()
    # doc_ref.set({
    #             'signalID'       : signalID, 
    #             'comingFrom'     : comingFrom,
    #             'errorMessage'   : errorMessage,
    #             'serverTimestamp': firestore.SERVER_TIMESTAMP
    #             })
    # doc_ref = db.collection('errors').document()
    # first insert in db...........................................
    spacetimeUTC = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')
    errorPlus3 = {
                  "signalID"       : signalID, 
                  "comingFrom"     : comingFrom,
                  "errorMessage"   : errorMessage,
                  "serverTimestamp": spacetimeUTC
                 }
    putResponse_errors = db_errors.put(errorPlus3)

    thisSubject = f'error when creating order at: {comingFrom}'
    mailResponse = send_simple_message(thisSubject, errorMessage).text

    # then send text & email .......................................
    dict_bothResponses = {'putResponse_errors': putResponse_errors, 'mailResponse': mailResponse}
    print('mailResponse', mailResponse)
    return dict_bothResponses
# print('fn_firestoreInsert_error()', fn_firestoreInsert_error('coming from mars', 'LTC_test_230408_121225', 'body body body'))
    
