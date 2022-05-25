import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 150)
import re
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
howManyReturned = 30
thisCoin        = "SOL"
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
    #I had done some tests with 24 as the year
    if (signal.id[-11:-9]      != "24"     and
        signal.get("m_sr")[:6] == 'passed' and
        signal.id[-7:-6]       == "2"):#twenty-something (it's the 2 in tens digit of the day)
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
        print(df_signals)

        # now for each signal, get oc...and errors
        # ORDERScREATING DOCS===================================================================
        thisSymbol = signal.get("ticker").replace("PERP", "") 
        ocResponses_docs = db.collection("ordersCreated") \
                .order_by('aa_spacetimeUTC') \
                .where('aa_signalID', '==', signal.id) \
                .get()
        
        if len(ocResponses_docs) == 0:
            print(f"conitinuing.....(skipping dt).....")
            continue
        # ORDERScREATING HEADERS-----------------------------------------------------
        # ORDERScREATING ROWS--------------------------------------------------------
        counter_oc = 1

        lastStatus_market = "dunnoYet"
        lastStatus_limit  = "dunnoYet"
        lastStatus_stop   = "dunnoYet"  

        for ocResponse_doc in ocResponses_docs:
            ocResponse_dict = ocResponse_doc.to_dict()
            this_aa_spacetimeUTC = ocResponse_dict.get('aa_spacetimeUTC')[7:21]

            ocResponse_dict.get('aa_signalID'    )[-4:],
            ocResponse_dict.get('aa_comingFrom'  ),
            this_aa_spacetimeUTC,
            thisOrderType  =  ocResponse_dict['info'].get('orderType')
            thisOrdStatus  =  ocResponse_dict['info'].get('ordStatus')
            ocResponse_dict.get('status'),
            ocResponse_dict.get('side'), 
            ocResponse_dict.get('type'), 
            ocResponse_dict.get('price'),
            ocResponse_doc.id[:4],
            ocResponse_dict.get('id')
          
            # print(
            #      f'{thisOrderType} = {thisOrdStatus}'
            #     )    

            counter_oc +=1
     
            if thisOrderType == "Market":
                lastStatus_market = thisOrdStatus
            elif thisOrderType == "Limit":
                lastStatus_limit = thisOrdStatus
            elif thisOrderType == "Stop":
                lastStatus_stop = thisOrdStatus
            else: 
                quit("wtf?: " + thisOrderType)

        if lastStatus_market == "dunnoYet":
            print(f"conitinuing.....(skipping {counter_s-1}).....")
            continue
        print(f'lastStatus_market: {lastStatus_market}')
        print(f'lastStatus_limit:  {lastStatus_limit}')
        print(f'lastStatus_stop:   {lastStatus_stop}')

        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print(f'howManyReturned was: {howManyReturned}\n'
        f'counter_s was: {counter_s}\n'
        f'counter_oc was: {counter_oc}'


    )

