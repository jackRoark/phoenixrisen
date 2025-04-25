# from google.cloud import firestore
# db = firestore.Client()
# doc_ref = db.collection('orderDictsP').document('240418_0007p')
# doc = doc_ref.get()
# if doc.exists:
#     print(doc.to_dict())
#     doc_data = doc.to_dict()
# else:
#     print("Document does not exist")
    

# list_orderDicts    = doc_data['data'] # list of coin/side dict pairs
# dict_lastOrderDict = list_orderDicts[-1]
# list_lastOrderDict = [dict_lastOrderDict]

# print(f'''
# list_orderDicts   ::{list_orderDicts   }
# dict_lastOrderDict::{dict_lastOrderDict}
# list_lastOrderDict::{list_lastOrderDict}
# ''')
# -----------------------------------
# receiveTriggered
key_value_pairs = [{'side': 'long', 'coin': 'AVAXUSDT'}, {'side': 'long', 'coin': 'MTLUSDT'}, {'side': 'long', 'coin': 'JTOUSDT'}, {'side': 'long', 'coin': 'METISUSDT'}, {'side': 'long', 'coin': 'SWELLUSDT'}, {'side': 'long', 'coin': 'SOLUSDT'}, {'side': 'long', 'coin': 'DOTUSDT'}]
# for pair in key_value_pairs:
#     try:
#         payload_dict    = [pair]
#         # payload_str     = json.dumps(payload_dict)
#         # payload_encoded = payload_str.encode()
#         # create_task(project, location, queue, payload_encoded, url)
#         print(payload_dict)
#     except Exception as e:
#         print(f"$$--fn_receiveTriggered::Failed to enqueue task for pair {pair}: {e}")
        
# ------------------------------
# to placeOrderLoop
dict_new      = {'side': 'long', 'coin': 'btcusdt'}
list_toSend   = [dict_new]
payload_dict  = {"list_toSend": list_toSend}
payload_dict['preferedIncoming'] = True
print(payload_dict)
{'list_toSend': [{'side': 'long', 'coin': 'btcusdt'}], 'preferedIncoming': True}

# to appendEither:
docRefPath   = 'orderDictsP/240418_0007p'
payload_dict = {"docRefPath": docRefPath, "dict_new": dict_new}
print(payload_dict)
{'docRefPath': 'orderDictsP/240418_0007p', 'dict_new': {'side': 'long', 'coin': 'btcusdt'}}

# to enqueue_individual_tasks
def enqueue_individual_tasks(project, location, queue, key_value_pairs, url):
    """
    Enqueue a separate Cloud Task for each key-value pair.
    """
    for pair in key_value_pairs:
        try:
            payload_dict    = [pair] # place order loop still accepting lists only
            # payload_str     = json.dumps(payload_dict)
            # payload_encoded = payload_str.encode()
            # create_task(project, location, queue, payload_encoded, url)
            print(payload_dict)
        except Exception as e:
            print(f"$$--fn_receiveTriggered::Failed to enqueue task for pair {payload_dict}: {e}")

enqueue_individual_tasks('project_id', 'location', 'queue_name', key_value_pairs, 'url')