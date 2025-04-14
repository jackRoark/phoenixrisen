from google.cloud import firestore
db = firestore.Client()
dict_new = {'coin': 'candle', 'side': 'long'}

timeName = '250404_1309'
messages = f'$$$ {timeName} prefered if/else--not prefered, count will increment\n'
docRef_counter      = db.collection('counters').document(timeName)
docRef_list_primary = db.collection('orderDicts').document(timeName)

def trigger_operation(list_toSend, messages, percentOfAccount=0.03):
    print(f'list_toSend::{list_toSend}, messages::{messages}, percentOfAccount::{percentOfAccount}')

def update_and_check( db: firestore.Client, 
                     docRef_counter: firestore.DocumentReference, docRef_list_primary: firestore.DocumentReference, 
                     dict_new: any, ) -> int:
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
        def update_in_transaction( transaction: firestore.Transaction, docRef_counter: firestore.DocumentReference, docRef_list_primary: firestore.DocumentReference, dict_new: any, ) -> int:
            # Read both documents before writing
            snap_counter      = docRef_counter.get(transaction=transaction)
            snap_list_primary = docRef_list_primary.get(transaction=transaction)

            # Get initial counter value
            if snap_counter.exists:
                count = snap_counter.get('count') or 0
            else:
                count = 0
            new_count = count + 1

            # Get initial list data and compute the new list
            # if snap_list_primary.exists:
            #     list_data = snap_list_primary.get('data') or []
            # else:
            #     list_data = []
            # new_list_data = list_data + [dict_new]  # Simulate ArrayUnion locally (but will add dupes
            # but won't affect us, since only unique coins come in per spaceTime)

            # Append to list (creates the list if it doesn't exist)
            transaction.set( docRef_list_primary, {'data': firestore.ArrayUnion([dict_new])}, merge=True, )

            # Increment counter (creates the counter if it doesn't exist)
            transaction.set(docRef_counter, {'count': new_count}, merge=True, )
            transaction.set(docRef_counter, {'count': firestore.Increment(1)}, merge=True)
            # Check if count == 7 and trigger operation
            if new_count == 7:
                list_data = snap_list_primary.get('data') 
                trigger_operation(list_data , f'$$$ count == 7\n')
            elif new_count > 7 and new_count <= 30:
                trigger_operation([dict_new], f'$$$ count > 7 ({count})\n')
            elif new_count < 7:
                trigger_operation([dict_new], f'$$$ count < 7 ({count})\n')
            # else:
            #     trigger_operation(new_count, f'$$$ count > 30\n', new_list_data)

            # return new_count

        # count = update_in_transaction( transaction, docRef_counter, docRef_list_primary, dict_new )
        update_in_transaction( transaction, docRef_counter, docRef_list_primary, dict_new )

    except Exception as e:
        print(f"Transaction failed: {e}")

# Test the function
# count = update_and_check(db, docRef_counter, docRef_list_primary, dict_new)
update_and_check(db, docRef_counter, docRef_list_primary, dict_new)
# print(count)
