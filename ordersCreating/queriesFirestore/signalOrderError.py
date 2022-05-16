# heirarchical:
# signal
#     order 
#         response
#         or  
#         error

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

thisCoin = "SNX"
thisTicker = thisCoin + "USDPERP"
# thisCoin = thisTicker.replace("USDPERP", "")

if select4:

    # signals, descending, for this coin ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    signals = db.collection("signals") \
        .where('ticker', '==', thisTicker) \
        .order_by('thisTimeBarClose', direction=firestore.Query.DESCENDING) \
        .limit(2) \
        .get()
    for signal in signals:  
        if signal.get("m_sr")[:6] == 'passed' or signal.get("m_sr")[:6] == 'failed' :
            print(f'{signal.id}  \n'            
               f'    upper            : {signal.get("bandUpper")}\n'
               f'    close            : {signal.get("close")}\n'
               f'    lower            : {signal.get("bandLower")}\n'
               f'    m_sr             : {signal.get("m_sr")}\n'
               f'    thisTimeBarClose : {signal.get("thisTimeBarClose")}\n'
                )

            thisSLid   = signal.id + "_sl"
            thisTPid   = signal.id + "_tp"
            deprecated = signal.id + "oc"
            signalID = thisCoin + "_" + signal.get("thisTimeBarClose").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]

            # order response, SL ====================================================
            print("----", thisSLid)
            oc = db.collection("ordersCreated").document(thisSLid).get()
            if oc.to_dict() != None:
                print(f'-------- clientOrderId: {oc.get("clientOrderId")}  \n'
                      f'-------- datetime     : {oc.get("datetime")}  \n'
                      f'-------- id           : {oc.get("id")}  \n'
                      f'-------- price        : {oc.get("price")}  \n'
                      f'-------- timeInForce  : {oc.get("timeInForce")}  \n'
                      f'-------- remaining    : {oc.get("remaining")}  \n'
                      f'-------- side         : {oc.get("side")}  \n'
                      f'-------- type         : {oc.get("type")}  \n'
                       )
            else:
                print(f'-------- nothing')

            # ----status for this order create attempt/response ~~~~~~~~~~~~~~~~~~~~~~
            print("'--------```` error for ", signalID)
            statuses = db.collection("status").where('originalSignalID', '==', signalID).get()
            # print("type", type(statuses))
            if len(statuses) > 0:
                for status in statuses:  
                    print(f'--------````  activeOrder      : {status.get("activeOrder")}          \n' 
                          f'--------````  cameFrom         : {status.get("cameFrom")}             \n' 
                          f'--------````  conditionOrder   : {status.get("conditionOrder")}       \n' 
                          # f'--------````  error            : {status.get("error")}                \n' 
                          f'--------````  errorMessage     : {status.get("errorMessage")}         \n' 
                          f'--------````  errorResolved    : {status.get("errorResolved")}        \n' 
                          # f'--------````  inPosition       : {status.get("inPosition")}           \n' 
                          f'--------````  openPosition     : {status.get("openPosition")}         \n' 
                          f'--------````  originalSignalID : {status.get("originalSignalID")}     \n' 
                          f'--------````  price_e          : {status.get("price_e")}              \n' 
                          f'--------````  price_tp         : {status.get("price_tp")}             \n' 
                          f'--------````  serverTimestamp  : {status.get("serverTimestamp")}      \n' 
                          f'--------````  trendUp          : {status.get("trendUp")}              \n' 
                           )
            else:
                print("(no error/status)")


            # order response, TP ====================================================
            print("----", thisTPid)
            oc = db.collection("ordersCreated").document(thisTPid).get()
            if oc.to_dict() != None:
                print(f'-------- clientOrderId: {oc.get("clientOrderId")}  \n'
                      f'-------- datetime     : {oc.get("datetime")}  \n'
                      f'-------- id           : {oc.get("id")}  \n'
                      f'-------- price        : {oc.get("price")}  \n'
                      f'-------- timeInForce  : {oc.get("timeInForce")}  \n'
                      f'-------- remaining    : {oc.get("remaining")}  \n'
                      f'-------- side         : {oc.get("side")}  \n'
                      f'-------- type         : {oc.get("type")}  \n'
                       )
            else:
                print(f'-------- nothing')

            # ----status for this order create attempt/response ~~~~~~~~~~~~~~~~~~~~~~
            print("'-------- ```````` error for ", signalID)
            statuses = db.collection("status").where('originalSignalID', '==', signalID).get()
            if len(statuses) > 0:
                for status in statuses:  
                    print(f'-------- ````````  activeOrder      : {status.get("activeOrder")}          \n' 
                          f'-------- ````````  cameFrom         : {status.get("cameFrom")}             \n' 
                          f'-------- ````````  conditionOrder   : {status.get("conditionOrder")}       \n' 
                          # f'-------- ````````  error            : {status.get("error")}                \n' 
                          f'-------- ````````  errorMessage     : {status.get("errorMessage")}         \n' 
                          f'-------- ````````  errorResolved    : {status.get("errorResolved")}        \n' 
                          # f'-------- ````````  inPosition       : {status.get("inPosition")}           \n' 
                          f'-------- ````````  openPosition     : {status.get("openPosition")}         \n' 
                          f'-------- ````````  originalSignalID : {status.get("originalSignalID")}     \n' 
                          f'-------- ````````  price_e          : {status.get("price_e")}              \n' 
                          f'-------- ````````  price_tp         : {status.get("price_tp")}             \n' 
                          f'-------- ````````  serverTimestamp  : {status.get("serverTimestamp")}      \n' 
                          f'-------- ````````  trendUp          : {status.get("trendUp")}              \n' 
                           )
            else:
                print("(no error/status)")

            # ----status for this order create attempt/response ~~~~~~~~~~~~~~~~~~~~~~
            status = db.collection("status").where('originalSignalID', '==', signalID).get()
            for statuses in status:  
                print("trf")
                print(statuses.get("errorResolved"))
                print(statuses.get("errorMessage"))

            # order response, old school =============================================
            print("----", deprecated)
            oc = db.collection("ordersCreated").document(deprecated).get()
            if oc.to_dict() != None:
                print(f'-------- clientOrderId: {oc.get("clientOrderId")}  \n'
                      f'-------- datetime     : {oc.get("datetime")}  \n'
                      f'-------- id           : {oc.get("id")}  \n'
                      f'-------- price        : {oc.get("price")}  \n'
                      f'-------- timeInForce  : {oc.get("timeInForce")}  \n'
                      f'-------- remaining    : {oc.get("remaining")}  \n'
                      f'-------- side         : {oc.get("side")}  \n'
                      f'-------- type         : {oc.get("type")}  \n'
                       )
            else:
                print(f'-------- nothing')

            # ----status for this order create attempt/response ~~~~~~~~~~~~~~~~~~~~~~
            print("'-------- ```````` error for ", signalID)
            statuses = db.collection("status").where('originalSignalID', '==', signalID).get()
            if len(statuses) > 0:
                for status in statuses:  
                    print(f'-------- ````````  activeOrder      : {status.get("activeOrder")}          \n' 
                          f'-------- ````````  cameFrom         : {status.get("cameFrom")}             \n' 
                          f'-------- ````````  conditionOrder   : {status.get("conditionOrder")}       \n' 
                          # f'-------- ````````  error            : {status.get("error")}                \n' 
                          f'-------- ````````  errorMessage     : {status.get("errorMessage")}         \n' 
                          f'-------- ````````  errorResolved    : {status.get("errorResolved")}        \n' 
                          # f'-------- ````````  inPosition       : {status.get("inPosition")}           \n' 
                          f'-------- ````````  openPosition     : {status.get("openPosition")}         \n' 
                          f'-------- ````````  originalSignalID : {status.get("originalSignalID")}     \n' 
                          f'-------- ````````  price_e          : {status.get("price_e")}              \n' 
                          f'-------- ````````  price_tp         : {status.get("price_tp")}             \n' 
                          f'-------- ````````  serverTimestamp  : {status.get("serverTimestamp")}      \n' 
                          f'-------- ````````  trendUp          : {status.get("trendUp")}              \n' 
                           )
            else:
                print("(no error/status)")
            # print(oc.to_dict())

            # print("----", thisTPid)
            # oc_TP = db.collection("ordersCreated").document(thisTPid).get()
            # print(oc_TP.to_dict())

            # print("----", deprecated)
            # oc_TP = db.collection("ordersCreated").document(thisTPid).get()
            # print(oc_TP.to_dict())

            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


        
