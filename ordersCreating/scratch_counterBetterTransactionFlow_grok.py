from google.cloud import firestore
db = firestore.Client()
dict_new = {'coin': 'ledge', 'side': 'long'}

timeName = '250404_1308'
messages = f'$$$ {timeName} prefered if/else--not prefered, count will increment\n'
docRef_counter = db.collection('counters').document(timeName)
docRef_list_primary = db.collection('orderDicts').document(timeName)

def trigger_operation(count, message, list_data):
    print(f'''
count::{count}
message::{message}
list_data::{list_data}
          ''')

def update_and_check(
    db: firestore.Client,
    docRef_counter: firestore.DocumentReference,
    docRef_list_primary: firestore.DocumentReference,
    dict_new: any,
) -> int:
    """
    Atomically increments a counter, appends to a list, and returns the counter value.

    Args:
        db: Firestore client
        docRef_counter: DocumentReference for the counter.
        docRef_list_primary: DocumentReference for the list.
        dict_new: The item to append to the list.

    Returns:
        The updated counter value.
    """
    try:
        transaction = db.transaction()

        @firestore.transactional
        def update_in_transaction(
            transaction: firestore.Transaction,
            docRef_counter: firestore.DocumentReference,
            docRef_list_primary: firestore.DocumentReference,
            dict_new: any,
        ) -> int:
            # Read both documents before writing
            snap_counter = docRef_counter.get(transaction=transaction)
            snap_list_primary = docRef_list_primary.get(transaction=transaction)

            # Get initial counter value
            if snap_counter.exists:
                count = snap_counter.get('count') or 0
            else:
                count = 0
            new_count = count + 1

            # Get initial list data and compute the new list
            if snap_list_primary.exists:
                list_data = snap_list_primary.get('data') or []
            else:
                list_data = []
            new_list_data = list_data + [dict_new]  # Simulate ArrayUnion locally

            # Append to list (creates the list if it doesn't exist)
            transaction.set(
                docRef_list_primary,
                {'data': firestore.ArrayUnion([dict_new])},
                merge=True,
            )

            # Increment counter (creates the counter if it doesn't exist)
            transaction.set(
                docRef_counter,
                {'count': new_count},
                merge=True,
            )

            # Check if count == 7 and trigger operation
            if new_count == 7:
                trigger_operation(new_count, "Counter reached 7", new_list_data)

            return new_count

        count = update_in_transaction(
            transaction, docRef_counter, docRef_list_primary, dict_new
        )
        return count

    except Exception as e:
        print(f"Transaction failed: {e}")
        return -1  # Indicate failure with a sentinel value

# Test the function
count = update_and_check(db, docRef_counter, docRef_list_primary, dict_new)
print(count)