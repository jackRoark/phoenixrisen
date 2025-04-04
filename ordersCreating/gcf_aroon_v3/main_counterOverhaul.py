import functions_framework
from google.cloud import firestore

db = firestore.Client()

# 3.) PLACE ORDER LOOP----------------------------------------------------------
def trigger_operation(document_ref, message, list_data):  # Add list_data
    # """Triggers the specific operation."""
    print(f"Triggering operation: {message} for document: {document_ref.id}")
    print(f"List data: {list_data}")
    # Replace with your actual operation

# 2.) update counter+list-------------------------------------------------------
# infamous count-7 block; wait, or send to PLACE ORDER LOOP
def handle_counter_and_list_update(counter_ref, list_ref, new_item):  # new_item
    # """Handles counter and list updates."""
    transaction = db.transaction()

    @firestore.transactional
    def update_and_check(transaction, counter_ref, list_ref, new_item):  # new_item
        snapshot = counter_ref.get(transaction=transaction)
        if snapshot.exists:
            transaction.update(counter_ref, {'count': firestore.Increment(1)})
            count = snapshot.get('count') + 1
        else:
            transaction.set(counter_ref, {'count': 1})
            count = 1

        # Update the list within the transaction
        transaction.update(list_ref, {'items': firestore.ArrayUnion([new_item])}, merge=True)

        if count == 7:
            list_snapshot = list_ref.get(transaction=transaction)  # Read list in transaction
            list_data = list_snapshot.get('items') or []
            trigger_operation(counter_ref, "Counter reached 7", list_data)  # Pass list_data

    update_and_check(transaction, counter_ref, list_ref, new_item)  # new_item

# 1.) ENTRANCE get params, build timeName---------------------------------------
# check prefered/(avoid-DEP); send to counter+list update
@functions_framework.cloud_event
def process_event(cloud_event):
    # """Cloud Function triggered by an event."""

    data = cloud_event.data
    event_type = data.get("type")
    document_id = data.get("document_id")

    if event_type == "my_event":  # Example event type
        counter_ref = db.collection('counters').document(document_id)
        list_ref = db.collection('my_lists').document(document_id)  # Separate collection
        new_item = data.get("item_data")  # Get the data to add to the list
        handle_counter_and_list_update(counter_ref, list_ref, new_item)  # new_item

    return "Event processed."