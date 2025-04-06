# counter increment````````vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
counter_ref = db.collection('counters').document(timeName)

@firestore.transactional
def safe_increment_counter(transaction, counter_ref):
    # Append to messages within the transaction
    global messages 
    messages += '$$$ counter--entering transaction\n'
    # This ensures the document exists and we get the current count atomically
    snapshot = counter_ref.get(transaction=transaction)
    if not snapshot.exists:
        # Initialize if doesn't exist
        transaction.set(counter_ref, {'count': 1})
        messages += f'$$$ counter--snapshot.exists if/else--no, count set to 1\n'
    else:
        # Atomically increment if exists
        transaction.set(counter_ref, {'count': firestore.Increment(1)}, merge=True)
        messages += f'$$$ counter--snapshot.exists if/else--yes, count incremented\n'
    return messages

# Initialize transaction
transaction = db.transaction()
try:
    messages = safe_increment_counter(transaction, counter_ref)
    doc = counter_ref.get()
    count = doc.to_dict().get('count', 7432)  # Default to 7432 if somehow missing
    messages += f'$$$ counter--transaction try/except--count::{count}\n'
    raise ValueError("This is a forced exception!")
except Exception as e:
    messages += f'$$$ counter--transaction try/except--fail::{e}\n'
    count = 0

# counter increment end```````^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^