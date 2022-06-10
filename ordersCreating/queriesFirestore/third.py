# see onenote:final entry strategerie
import json
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 150)
import re
# import firebase_admin
# from firebase_admin import credentials
# from firebase_admin import firestore
# cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
# firebase_admin.initialize_app(cred)
# db = firestore.client()
import ccxt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
import config
exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})
sys.path.append('D:/_/gitRepos/phoenixRisen//ordersCreating/gcf_mothersDay/')
from fn_firestoreInsert import *
from time import sleep

# ~~~~~~~~
print(__file__)

howManyReturned = 5000
# two ways to query|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
returnAll       = False
if returnAll:
    # will be determined later per iteration
    thisCoin        = "dunnoYet"
    thisSymbol      = thisCoin + "/USD:USD" #for fetchOrder
else:
    # define now
    thisCoin        = "link"
    thisSymbol      = thisCoin + "/USD:USD" #for fetchOrder


# SIGNAL DOCS===================================================================================
if returnAll:
    signals = db.collection("signals") \
        .order_by('thisTimeBarClose', direction=firestore.Query.DESCENDING) \
        .limit(howManyReturned) \
        .get()
else:
    thisTicker = thisCoin.upper() + "USDPERP"
    # .where('m_sr', '==', 'passedShort-sr') \ -->requires index
    signals = db.collection("signals") \
        .where('ticker', '==', thisTicker) \
        .order_by('thisTimeBarClose', direction=firestore.Query.DESCENDING) \
        .limit(howManyReturned) \
        .get()

counter_s = 1
for signal in signals:    
    if (
        signal.id[-11:-9]      != "24"     and #I had done some tests with 24 as the year
        signal.get("m_sr")[:6] == 'passed' and
            (
            signal.id[-7:-6]       == "3"      #and #thirty-something (it's the 3 in tens digit of the day)
            or  
            signal.id[-7:-6]       == "2"      #and #twenty-something (it's the 2 in tens digit of the day)
            or  
            signal.id[-8:-7]       == "6"      #month of june
            )
        # signal.id              == "SOL_220527-1640"
        ):
        # SIGNAL HEADERS-------------------------------------------------------------
        df_signals = pd.DataFrame(columns = [
            'signalID', 
            'm_sr', 
            'bandLower',
            'close',
            'bandUpper',
            ])
        # SIGNAL ROW-----------------------------------------------------------------
        df_signals.loc[counter_s] = [
            signal.id,
            signal.get("m_sr"),
            round(float(signal.get("bandUpper")), 4),
            round(float(signal.get("close")), 4),
            round(float(signal.get("bandLower").replace("x",""), ),4)
        ]
        counter_s +=1

        # now for each signal, get oc...and errors
        # ORDERScREATING DOCS===================================================================
        ocResponses_docs = db.collection("ordersCreated") \
                .order_by('aa_spacetimeUTC') \
                .where('aa_signalID', '==', signal.id) \
                .get()
        
        # if no OCs for this signal, skip, goto next item in loop
        if len(ocResponses_docs) == 0:
            print(f"conitinuing.....(skipping {signal.id} because collection contains no docs).....")
            continue
        # only print if OCs exist
        print(df_signals)
        # ORDERScREATING HEADERS-----------------------------------------------------
        # ORDERScREATING ROWS--------------------------------------------------------

        lastStatus_market = "dunnoYet"
        lastStatus_limit  = "dunnoYet"
        lastStatus_stop   = "dunnoYet"  

        for ocResponse_doc in ocResponses_docs:
            ocResponse_dict = ocResponse_doc.to_dict()
            this_aa_spacetimeUTC = ocResponse_dict.get('aa_spacetimeUTC')[7:21]

            #for fetchOrder
            thisCoin   = ocResponse_dict['info'].get('symbol').replace("USD", "")
            thisSymbol = thisCoin + "/USD:USD"

            ocResponse_dict.get('aa_signalID'    )[-4:],
            ocResponse_dict.get('aa_comingFrom'  ),
            this_aa_spacetimeUTC,
            thisOrderType = ocResponse_dict['info'].get('orderType')
            thisOrdStatus = ocResponse_dict['info'].get('ordStatus')
            thisOrderID   = ocResponse_dict['info'].get('orderID')
            ocResponse_dict.get('status'),
            ocResponse_dict.get('side'), 
            ocResponse_dict.get('type'), 
            ocResponse_dict.get('price'),
            ocResponse_doc.id[:4],
            ocResponse_dict.get('id')
          
            # print(
            #      f'{thisOrderType} = {thisOrdStatus}; orderID={thisOrderID}'
            #     )    

     
            # pile up each value until the most recent one remains
            if thisOrderType == "Market":
                lastStatus_market = thisOrdStatus
                orderID_market    = thisOrderID
            elif thisOrderType == "Limit":
                lastStatus_limit = thisOrdStatus
                orderID_limit    = thisOrderID
            elif thisOrderType == "Stop":
                lastStatus_stop = thisOrdStatus
                orderID_stop    = thisOrderID
            else: 
                quit("wtf?: " + thisOrderType)

        print(f'showing these before getting the new oc responses:\n'
              f'lastStatus_market: {lastStatus_market} \n'
              f'lastStatus_limit:  {lastStatus_limit}  \n'
              f'lastStatus_stop:   {lastStatus_stop}   \n'
              )

        # a market had to have been created for the position to exist, otherwise goto 
        # next signal (but probably need to show this anyway)
        # if lastStatus_market == "dunnoYet":
        #     print(f"conitinuing.....(skipping {counter_s-1}).....")
        #     continue
        # -->yeah, don't goto next, just handle it below

        # now get/insert oc response for each that still doesn't have its final value
        if lastStatus_market != "Filled" and lastStatus_market != "dunnoYet":
            thisOrderResponse = exchange.fetchOrder(orderID_market, thisSymbol)
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signal.id, "third_market")
            lastStatus_market__new = thisOrderResponse['info'].get('ordStatus')
            print(f'lastStatus_market was {lastStatus_market} and now it\'s {lastStatus_market__new}')
        else:
            print("market was all set (" + lastStatus_market + ")")

        print("NOT waiting 2 sec.....")
        # sleep(2)
        
        if lastStatus_limit != "Filled" and lastStatus_limit != "Canceled" and lastStatus_limit != "dunnoYet":
            thisOrderResponse = exchange.fetchOrder(orderID_limit, thisSymbol)
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signal.id, "third_limit")
            lastStatus_limit__new = thisOrderResponse['info'].get('ordStatus')
            print(f'lastStatus_limit was {lastStatus_limit} and now it\'s {lastStatus_limit__new}')
        else:
            print("limit was all set (" + lastStatus_limit + ")")

        if lastStatus_stop != "Filled" and lastStatus_stop != "Deactivated" and lastStatus_stop != "dunnoYet":
            thisOrderResponse = exchange.fetchOrder(orderID_stop, thisSymbol)
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signal.id, "third_stop")
            lastStatus_stop__new = thisOrderResponse['info'].get('ordStatus')
            print(f'lastStatus_stop was {lastStatus_stop} and now it\'s {lastStatus_stop__new}')
        else:
            print("stop was all set (" + lastStatus_stop + ")")

        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print(f'howManyReturned was: {howManyReturned}\n'
      f'counter_s was: {counter_s}\n'
      )

