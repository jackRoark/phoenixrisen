# from https://gemini.google.com/u/1/app/d6c527c5c34b1524
# for ordersCreating\gcf_aroon_v3\main.py counter increment

import functions_framework
from google.cloud import firestore

db = firestore.Client()

def trigger_operation(document_ref, message):   
    # """Triggers the specific operation."""
    print(f"Triggering operation: {message} for document: {document_ref.id}")
    # Replace with your actual operation (e.g., send notification, update another document)

def handle_counter_update(counter_ref):
    # # """Handles counter updates."""
    transaction = db.transaction()

    @firestore.transactional
    def update_and_check(transaction, counter_ref):
        snapshot = counter_ref.get(transaction=transaction)
        if snapshot.exists:
            transaction.update(counter_ref, {'count': firestore.Increment(1)})
            count = snapshot.get('count') + 1 #predict the updated value
        else:
            transaction.set(counter_ref, {'count': 1})
            count = 1

        if count == 7:
            trigger_operation(counter_ref, "Counter reached 7")

    update_and_check(transaction, counter_ref)

def handle_list_update(list_ref, new_key):
    # # """Handles list updates."""
    transaction = db.transaction()

    @firestore.transactional
    def update_and_check(transaction, list_ref, new_key):
        snapshot = list_ref.get(transaction=transaction)
        if snapshot.exists:
            current_list = snapshot.get('items') or [] #Handles non-initialized lists
            current_list.append(new_key)
            transaction.update(list_ref, {'items': current_list})
            list_length = len(current_list)
        else:
            transaction.set(list_ref, {'items': [new_key]})
            list_length = 1

        if list_length == 7:
            trigger_operation(list_ref, "List length reached 7")

    update_and_check(transaction, list_ref, new_key)

@functions_framework.cloud_event
def process_event(cloud_event):
    # # """Cloud Function triggered by an event."""
    data = cloud_event.data
    event_type = data.get("type")
    document_id = data.get("document_id")

    if event_type == "counter_update":
        counter_ref = db.collection('counters').document(document_id)
        handle_counter_update(counter_ref)
    elif event_type == "list_update":
        list_ref = db.collection('lists').document(document_id)
        new_key = data.get("new_key")
        handle_list_update(list_ref, new_key)

    return "Event processed."



# instead of insomnia, set up about 30 of these in a bat
gcloud functions call process_event --data='{"counter_id": "my_counter"}'
