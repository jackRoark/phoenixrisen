import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
import datetime
from google.api_core.datetime_helpers import DatetimeWithNanoseconds
# ~~~~~~~~
print(__file__)

# don't forget to import google api. see above
endDate = DatetimeWithNanoseconds(2022,7, 26, 6, 21, 2, 926000, tzinfo=datetime.timezone.utc)


error_documents = db.collection("errors") \
    .where('serverTimestamp', '>', endDate) \
    .order_by('serverTimestamp', direction=firestore.Query.DESCENDING) \
    .limit(4) \
    .get()

counter = 1
filterHour  = False
for error_doc in error_documents:
    # print doc to see that it's a DocumentSnapshot
    # print(error_doc)

    error_dict = error_doc.to_dict()

    # print this dict to see DatetimeWithNanoseconds
    # print(error_dict)

    error_json = json.dumps(error_dict, indent = 4, sort_keys=True, default=str) # see SO 11875770 

    # genius
    # set filter to true if you want to see only when first a matches second a
    if filterHour:
        # a = error_dict.get("signalID")[:-2] gotta change this now that there's a subAcctName suffix
        pass
    else:
        a = "BNB_240326-23" #same and nothing
    if a == "BNB_240326-23":


        # if '_LIQ' in error_dict.get('errorMessage'):
        # if '11074' in error_dict.get('errorMessage'):
        # if 'LEV' in error_dict.get('errorMessage'):
        # if 'SNX' in error_dict.get('signalID'):
        # phemex {"code":11082,"msg":"TE_CANNOT_COVER_ESTIMATE_ORDER_LOSS","data":null}
        # phemex {"code":11011,"msg":"TE_REDUCE_ONLY_ABORT"               ,"data":null}
        # phemex {"code":11001,"msg":"TE_NO_ENOUGH_AVAILABLE_BALANCE"     ,"data":null}
        # if '11082' in error_dict.get('errorMessage'):
        print(error_doc.id)
        print(counter, error_json)


    counter +=1

