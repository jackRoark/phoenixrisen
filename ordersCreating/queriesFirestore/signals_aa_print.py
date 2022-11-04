import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 150)
import re
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *
import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
# ~~~~~~~~
print(__file__)
# two ways to query|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
returnAll       = False
howManyReturned = 2
thisCoin        = "TRX"
# SIGNAL DOCS===================================================================================
if returnAll:
    signals = db.collection("signals") \
        .order_by('thisTimeBarClose', direction=firestore.Query.DESCENDING) \
        .limit(howManyReturned) \
        .get()
else:
    thisTicker = thisCoin + "USDPERP"
    signals = db.collection("signals") \
        .where('ticker', '==', thisTicker) \
        .order_by('thisTimeBarClose', direction=firestore.Query.DESCENDING) \
        .limit(howManyReturned) \
        .get()



counter_s = 1
for signal in signals:  
    if signal.id[-11:-9] != "24":#I had don't some tests with 24 as the year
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
            float(signal.get("bandUpper")),
            float(signal.get("close")),
            float(signal.get("bandLower").replace("x",""))
        ]
        counter_s +=1
        print(df_signals)

        # now for each signal, get oc...and errors
        # ORDERScREATING DOCS===================================================================
        thisSymbol = signal.get("ticker").replace("PERP", "") 
        ocResponses_docs = db.collection("ordersCreated") \
                .order_by('aa_spacetimeUTC', direction=firestore.Query.DESCENDING) \
                .where('aa_signalID', '==', signal.id) \
                .limit(8) \
                .get()
        # ORDERScREATING HEADERS-----------------------------------------------------
        df_ocs = pd.DataFrame(columns=[
            'signalID',   
            'comingFrom', 
            'spacetime',
            'orderType',     
            'ordStatus',     
            'status',        
            'side',          
            'type',          
            'price',         
            'docID',
            'orderID'
            ]) 
        # ORDERScREATING ROWS--------------------------------------------------------
        counter_oc = 1
        for ocResponse_doc in ocResponses_docs:
            ocResponse_dict = ocResponse_doc.to_dict()
            this_aa_spacetimeUTC = ocResponse_dict.get('aa_spacetimeUTC')[7:21]
            df_ocs.loc[counter_oc] = [
                ocResponse_dict.get('aa_signalID'    )[-4:], gotta change this now that there's a subAcctName suffix
                ocResponse_dict.get('aa_comingFrom'  ),
                this_aa_spacetimeUTC,
                ocResponse_dict['info'].get('orderType'),
                ocResponse_dict['info'].get('ordStatus'),
                ocResponse_dict.get('status'),
                ocResponse_dict.get('side'), 
                ocResponse_dict.get('type'), 
                ocResponse_dict.get('price'),
                ocResponse_doc.id[:4],
                ocResponse_dict.get('id')#[:8]
            ]
            # PRINT ONE$$$$$$$$$#$#$$#$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$##
            if ocResponse_dict.get('aa_comingFrom'  ) == "first_oc_EntrySLm_long":
                # sorted__ocResponse_str = json.dumps(ocResponse_dict, sort_keys=True, indent=4)
                # backToJson = json.dump(sorted__ocResponse_str)
                fn_jsonResultsToFile("first_oc_EntrySLm_long", ocResponse_dict)
            counter_oc +=1
        # print(df_ocs)

        # ...and errors
        # ERRORS DOCS===========================================================================
        error_docs = db.collection("errors") \
            .order_by('serverTimestamp', direction=firestore.Query.DESCENDING) \
            .where('signalID', '==', signal.id) \
            .limit(9) \
            .get()

        # ERRORS HEADERS-------------------------------------------------------------
        df_errors = pd.DataFrame(columns=[
            'signalID'       ,
            'comingFrom'     ,
            'spacetime',
            'errorMessage'   ,         
            'docID'  
            ])
        # ERRORS ROWS----------------------------------------------------------------
        counter_error = 1
        for error_doc in error_docs:
            error_dict = error_doc.to_dict()
            this_serverTimestamp = re.sub('[:\.\s]', '_', str(error_dict.get('serverTimestamp'))[11:26].replace(":","",1).replace("-",""))
            df_errors.loc[counter_error] = [
                error_dict.get('signalID'    )[-4:],
                error_dict.get('comingFrom'  ),
                this_serverTimestamp,
                error_dict.get('errorMessage')[:50],
                error_doc.id[:5]
            ]
            counter_error +=1
        # print(df_errors)

        # concat df_ocs and df_errors===========================================================
        df_ocsAndErrors = pd.merge(df_ocs, df_errors, how="outer").sort_values("spacetime", ascending=False)

        colsInOrder = ['signalID','comingFrom','spacetime','orderType','ordStatus',
                        'status','side','type','price','docID','errorMessage',
                        'orderID']
        df_ocsAndErrors = df_ocsAndErrors[colsInOrder]
        print(df_ocsAndErrors)

        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


