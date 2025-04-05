from google.cloud import firestore

def update_and_check(db: firestore.Client, counter_ref: firestore.DocumentReference, primary_list_ref: firestore.DocumentReference, new_item: any):
    """
    Updates a counter and conditionally adds an item to an array within a Firestore transaction.

    Args:
        db: Firestore client
        counter_ref: DocumentReference to the counter document.
        primary_list_ref: DocumentReference to the document containing the array.
        new_item: The item to add to the array.
    """
    try:
        transaction = db.transaction()
        @firestore.transactional
        def update_in_transaction(transaction, counter_ref, primary_list_ref, new_item):
            counter_snapshot = counter_ref.get(transaction=transaction) # Get the snapshot for counter

            if counter_snapshot.exists:
                # Read the current count from the document
                current_count = counter_snapshot.get('count') or 0  # Handle the case where 'count' doesn't exist
                if not isinstance(current_count, int):
                    raise ValueError("'count' field is not an integer")

                # Increment the counter within the transaction
                transaction.update(counter_ref, {'count': firestore.Increment(1)})
                new_count = current_count + 1

            else:
                # Create the counter document and set the initial count
                transaction.set(counter_ref, {'count': 1})
                new_count = 1

            # Update the primary list (create if it doesn't exist, merge otherwise)
            primary_list_snapshot = primary_list_ref.get(transaction=transaction)

            if primary_list_snapshot.exists:
                # Document exists, so append to the list
                current_items = primary_list_snapshot.get('items') or [] # get the current values of the list
                if not isinstance(current_items, list):
                    raise ValueError("'items' field is not a list")

                current_items.append(new_item) # append our new item
                transaction.set(primary_list_ref, {'items': current_items}) # replace with our new list
            else:
                # Document doesn't exist, so create the list
                transaction.set(primary_list_ref, {'items': [new_item]})  # Create the document if it doesn't exist

            # Check if the counter reached the threshold
            if new_count == 7:
                # Read the items for the most up-to-date primary_list from the transaction
                # Read the current values of the items in the array
                primary_list_final_snapshot = primary_list_ref.get(transaction=transaction)
                primary_list_data = primary_list_final_snapshot.get('items') or []
                if not isinstance(primary_list_data, list):
                    raise ValueError("'items' field is not a list")

                trigger_operation(counter_ref, "Counter reached 7", primary_list_data)

        update_in_transaction(transaction, counter_ref, primary_list_ref, new_item) # Call the transaction to run.
        return True

    except Exception as e:
        print(f"Transaction failed: {e}")
        return False
