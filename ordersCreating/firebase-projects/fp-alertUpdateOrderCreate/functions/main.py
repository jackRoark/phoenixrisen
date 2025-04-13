from firebase_functions.firestore_fn import (
  on_document_updated,
  Event,
  Change,
  DocumentSnapshot,
)

@on_document_updated(document="orderDicts/{documentID}")
def fn_printTest(event: Event[Change[DocumentSnapshot]]) -> None:
    print("Function Triggered!")
    # Get a dictionary representing the document
    # e.g. {'name': 'Marie', 'age': 66}
    # Get an object with the current document values.
    try:
        new_value = event.data.after.to_dict()
        old_value = event.data.before.to_dict()

        print("New value:", new_value)
        print("Old value:", old_value)

        # Access a particular field as you would any dictionary
        # name = new_value["name"]

        # Perform more operations ...
    except Exception as e:
        print(f"Error in Firestore function: {e}")