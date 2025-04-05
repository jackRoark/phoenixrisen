# ok. so let's simplify our best revised code by doing this: 
# first of all, use MY variable names:
# ~~docRef_counter for counter document reference we're incrementing
# ~~docRef_list_primary for list we're appending to document reference
# ~~snap_counter for snapshot of counter we're incrementing
# ~~snap_list_primary for snapshot of list  we're appedning to
# ~~dict_new for the new item coming in
# ~~data for the key name that  dict_new will be appended to
# ~~count for the value of the counter
# in the Transaction, do this:
# ~~append to list (do not check if it exists first, create if it doesn't atomically, by using the transaction version of docRef_list_primary.set({'data': firestore.ArrayUnion([dict_new])}, merge=True))
# ~~increment counter first (do not check if it exists first)
# ~~then retrieve its value 
# ~~then check if count == 7
# ~~return value of count in update_and_check (iow, I want that acccess to that value by doing this: count = update_in_transaction(transaction, ...)
# ~~omit "if not isinstance(current_items, list)"
# ~~do not call any print()s


from google.cloud import firestore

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
            # Append to list (creates the list if it doesn't exist)
            transaction.set(
                docRef_list_primary,
                {'data': firestore.ArrayUnion([dict_new])},
                merge=True,
            )

            # Increment counter (creates the counter if it doesn't exist)
            transaction.update(docRef_counter, {'count': firestore.Increment(1)})

            # Retrieve the updated counter value
            snap_counter = docRef_counter.get(transaction=transaction)
            count = snap_counter.get('count')

            # Check if count == 7 and trigger operation
            if count == 7:
                trigger_operation(docRef_counter, "Counter reached 7", [])

            return count

        count = update_in_transaction(
            transaction, docRef_counter, docRef_list_primary, dict_new
        )
        return count

    except Exception as e:
        print(f"Transaction failed: {e}")
        return -1  # Indicate failure with a sentinel value

