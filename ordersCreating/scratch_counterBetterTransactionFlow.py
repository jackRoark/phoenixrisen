import functions_framework
from google.cloud import firestore

db = firestore.Client()


def trigger_operation(document_ref, message, item_data):  # Changed item_data name
    """Triggers the specific operation."""
    print(f"Triggering operation: {message} for document: {document_ref.id}")
    print(f"Item data: {item_data}")  # Changed item_data name
    # Replace with your actual operation


def handle_secondary_list_update(secondary_list_ref, new_item):
    """Handles updating the secondary list (no counter)."""

    try:
        secondary_list_ref.update({'items': firestore.ArrayUnion([new_item])}, merge=True)
    except Exception as e:
        print(f"Error updating secondary list: {e}")
        # Handle the error appropriately (e.g., log it, retry)

def handle_counter_and_primary_list_update(
    counter_ref, primary_list_ref, new_item
):  # Remains unchanged
    """Handles counter and primary list updates."""

    transaction = db.transaction()

    @firestore.transactional
    def update_and_check(transaction, counter_ref, primary_list_ref, new_item):
        snapshot = counter_ref.get(transaction=transaction)
        if snapshot.exists:
            transaction.update(counter_ref, {'count': firestore.Increment(1)})
            count = snapshot.get('count') + 1
        else:
            transaction.set(counter_ref, {'count': 1})
            count = 1

        # Update the primary list within the transaction
        transaction.update(
            primary_list_ref, {'items': firestore.ArrayUnion([new_item])}, merge=True
        )

        if count == 7:
            primary_list_snapshot = primary_list_ref.get(transaction=transaction)
            primary_list_data = primary_list_snapshot.get('items') or []
            trigger_operation(counter_ref, "Counter reached 7", primary_list_data)

    update_and_check(counter_ref, primary_list_ref, new_item)


@functions_framework.cloud_event
def process_event(cloud_event):
    """Cloud Function triggered by an event."""

    data = cloud_event.data
    event_type = data.get("type")
    document_id = data.get("document_id")

    if event_type == "primary_event":
        counter_ref = db.collection('counters').document(document_id)
        primary_list_ref = db.collection('primary_lists').document(document_id)
        new_item = data.get("item_data")
        handle_counter_and_primary_list_update(counter_ref, primary_list_ref, new_item)

    elif event_type == "secondary_event":
        secondary_list_ref = db.collection('secondary_lists').document(document_id)
        new_item = data.get("item_data")
        handle_secondary_list_update(secondary_list_ref, new_item)
        # Trigger operation *after* secondary list update in process_event
        trigger_operation(secondary_list_ref, "Secondary item was added", new_item)
