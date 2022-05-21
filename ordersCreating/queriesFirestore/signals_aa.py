import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 100)
import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
# ~~~~~~~~
print(__file__)



# SIGNAL DOCS==================================================================================
signals = db.collection("signals") \
    .order_by('thisTimeBarClose', direction=firestore.Query.DESCENDING) \
    .limit(25) \
    .get()

counter_s = 1
for signal in signals:  
    # SIGNAL HEADERS-----------------------------------------------------------------
    df_signals = pd.DataFrame(columns = [
        'signalID', 
        'm_sr', 
        'bandLower',
        'close',
        'bandUpper',
        ])
    # SIGNAL ROW---------------------------------------------------------------------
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
    # ORDERScREATING DOCS======================================================================
    thisSymbol = signal.get("ticker").replace("PERP", "") 
    ocResponses_docs = db.collection("ordersCreated") \
            .order_by('aa_spacetimeUTC', direction=firestore.Query.DESCENDING) \
            .where('aa_signalID', '==', signal.id) \
            .limit(8) \
            .get()
    # ORDERScREATING HEADERS---------------------------------------------------------
    df_ocs = pd.DataFrame(columns=[
        'aa_signalID',   
        'aa_comingFrom', 
        'aa_spacetimeUTC',
        'orderType',     
        'ordStatus',     
        'status',        
        'side',          
        'type',          
        'price',         
        'id',            
        'docID'  
        ])
    # ORDERScREATING ROWS------------------------------------------------------------
    counter_oc = 1
    for ocResponse_doc in ocResponses_docs:
        ocResponse_dict = ocResponse_doc.to_dict()
        df_ocs.loc[counter_oc] = [
            ocResponse_dict.get('aa_signalID'    ),
            ocResponse_dict.get('aa_comingFrom'  ),
            ocResponse_dict.get('aa_spacetimeUTC'),
            ocResponse_dict['info'].get('orderType'),
            ocResponse_dict['info'].get('ordStatus'),
            ocResponse_dict.get('status'),
            ocResponse_dict.get('side'), 
            ocResponse_dict.get('type'), 
            ocResponse_dict.get('price'),
            ocResponse_dict.get('id'),
            ocResponse_doc.id
        ]
        counter_oc +=1
    print(df_ocs)

    # ...and errors
    # ERRORS DOCS===============
    error_docs = db.collection("errors") \
        .where('signalID', '==', signal.id) \
        .limit(9) \
        .get()
    # ORDERScREATING HEADERS---------------------------------------------------------
    df_errors = pd.DataFrame(columns=[
        'signalID'       ,
        'comingFrom'     ,
        'serverTimestamp',
        'errorMessage'   ,         
        'docID'  
        ])
    # ORDERScREATING ROWS------------------------------------------------------------
    counter_error = 1
    for error_doc in error_docs:
        error_dict = error_doc.to_dict()
        df_errors.loc[counter_error] = [
            error_dict.get('signalID'    ),
            error_dict.get('comingFrom'  ),
            error_dict.get('serverTimestamp'),
            error_dict.get('errorMessage'),
            error_doc.id
        ]
        counter_error +=1
    print(df_errors)






    # concat df_ocs and df_errors
    # print(df_ocsAndErrors)
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# and errors (2 of 4)


# concat them (3 of 4)


# display them (4 of 4)



