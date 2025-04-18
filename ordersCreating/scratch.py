from google.cloud import firestore
from google.cloud.firestore_v1 import FieldFilter
import time

# db = firestore.Client()
# coin = "TLMUSDT"
# prefered_ref = db.collection('preferedAvoid')
# results = query.get()
# print(len(results) > 0)
# from google.cloud import firestore
# import time

db = firestore.Client()
coin = "symbol_phemex"  # Using your value from dict_new['coin']

# --- Timing the Collection Query ---
start_time_collection = time.time()  # Start timer
prefered_ref = db.collection('preferedAvoid')
# query = prefered_ref.where("coins_prefered", "array_contains", coin)
query = prefered_ref.where(filter=FieldFilter("coins_prefered", "array_contains", coin)).limit(1)
results = query.get()
collection_result = len(results) > 0
end_time_collection = time.time()  # End timer
collection_duration = end_time_collection - start_time_collection

# --- Timing the Single Document Fetch ---
start_time_document = time.time()  # Start timer
doc_ref = db.collection('preferedAvoid').document('prefered')
dict_prefered = doc_ref.get().to_dict() or {}
coins_prefered = dict_prefered.get('coins_prefered', [])
document_result = coin in coins_prefered
end_time_document = time.time()  # End timer
document_duration = end_time_document - start_time_document

# --- Print Results ---
print(f"Collection Query Result: {collection_result}")
print(f"Collection Query Time: {collection_duration:.6f} seconds")
print(f"Document Fetch Result: {document_result}")
print(f"Document Fetch Time: {document_duration:.6f} seconds")
print(f"Time Difference (Collection - Document): {(collection_duration - document_duration):.6f} seconds")