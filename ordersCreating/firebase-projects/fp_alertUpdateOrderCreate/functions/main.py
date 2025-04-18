# for index.py --------------------------------------------------
from index import hello_world  # Import the decorated function from index.py

# Re-export the function (required for Firebase Functions to recognize it)
__all__ = ['hello_world']




# for main.py ----------------------------------------------------
from firebase_functions.firestore_fn import (
  on_document_updated,
  Event,
  Change,
  DocumentSnapshot,
)

@on_document_updated(document="orderDicts/{documentID}")
def fn_printTest(event: Event[Change[DocumentSnapshot]]) -> None:
    try:
        new_value = event.data.after.to_dict()
        old_value = event.data.before.to_dict()
        timeName  = event.params['documentID']

        print(f"{timeName}---data 'after' only::{len(new_value['data'])}::{new_value['data']}"
              )

    except Exception as e:
        print(f"Error in Firestore function: {e}")
