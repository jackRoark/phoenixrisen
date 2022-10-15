# see also statusUpdateAll.py for upserting all or scratch_insert_status.py for 
# upserting one; and fn_firestoreInsert.py/fn_listOfCoins(returnThisMany=129)
import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 150)
# ~~~~~~~~
print(__file__)

status_documents = db.collection("status") \
.order_by('serverTimestamp', direction=firestore.Query.DESCENDING) \
.limit(150) \
.get()

# |||||||||||||||||||||||||||||||||||
doSingleCoinOnly = False
thisCoin = 'knc'
forPostgres = False

list_statuses = []
list_coinsForPostgres = []



counter = 1
counterInner = 1
for status_doc in status_documents:  

    # turn document snapshot into dict:
    status_dict   = status_doc.to_dict()
    json_statuses = json.dumps(status_dict, indent = 4, sort_keys=True, default=str) # see SO 11875770
    this_coin        = status_doc.id
    this_cross21200  = status_dict.get('cross21200')
    this_longIsOpen  = status_dict.get('longIsOpen')
    this_shortIsOpen = status_dict.get('shortIsOpen')
    this_date        = status_dict.get('serverTimestamp')
    this_cameFrom  = status_dict.get('cameFrom')
                
#region: foo
    
    # BY COIN``````````````````````````````````````````
    if doSingleCoinOnly:
        if thisCoin.upper() in status_doc.id:
            print(counter, status_doc.id,json_statuses)
    # BY CROSS21200````````````````````````````````````
    # if status_dict.get('cross21200'):

    # BY order created`````````````````````````````````
    # if (not status_dict.get('cross21200') 
    #     and 
    #         (
    #              status_dict.get('longIsOpen')
    #             and 
    #             not status_dict.get('shortIsOpen')
    #         )
    #     ):

    # # BY wheverthefuck`````````````````````````````````
    # if (
    #     # not status_dict.get('cross21200') 
    #     # and 
    #     #     (
    #             this_longIsOpen  
    #             or
    #             this_shortIsOpen 
    #     #     )
    #     ):

    #    print(counterInner, status_doc.id, this_cross21200, this_longIsOpen,this_shortIsOpen)
    #    counterInner +=1


    # BY ALL (from list to dataframe)
    # print(counter, status_doc.id,json_statuses)
#endregion

    # either way (SO 31175223)    
    # list_statuses.append(tuple([this_coin, this_date, this_cross21200, this_longIsOpen, this_shortIsOpen]))
    list_statuses.append((this_coin, this_date, this_cross21200, this_longIsOpen, this_shortIsOpen, this_cameFrom))
    counter +=1

    if forPostgres:
        list_coinsForPostgres.append(this_coin)
    else:
        df_statuses = pd.DataFrame(list_statuses)
        df_statuses.columns = ["coin", "date", "cross21200", "longIsOpen", "shortIsOpen", "cameFrom"]
    # df_statuses.sort_values(by="coin", inplace=True, ascending=True)
    # df_statuses.to_csv("c:/temp/missingOne.csv")
    # df_statuses.set_index('date', inplace=True)
    # df_statuses.style.format({"date": lambda t: t.strftime("%m/%d/%Y")}) 
    # df_statuses.date = df_statuses.date.dt.strftime('%m%d_%H:%M:%S.%f')

if not doSingleCoinOnly and not forPostgres:
    print(df_statuses) 
if forPostgres:
    print(len(list_coinsForPostgres[:-4]))
    print(list_coinsForPostgres[:-4])
    # ^^^ removed last 4: 'tomo', 'LUNA', 'BUB', 'dunnoYet'
print("^^^^^^^^^^^^^^^^^^^^^^^^^^^", __file__, "^^^^^^^^^^^^^^^^^^^^^^^^^^^")


