from google.cloud import firestore
db = firestore.Client()

def run_transaction(new_entry):
    docRef_counter = db.collection('counters').document('my_counter')
    docRef_list = db.collection('lists').document('my_list')
    
    try:
        transaction = db.transaction()
        
        @firestore.transactional
        def update_in_transaction(transaction, docRef_counter, docRef_list, new_entry):
            # 1. Increment counter (atomic, no read needed)
            transaction.update(docRef_counter, {
                'count': firestore.Increment(1)
            })
            
            # 2. Get current count value (must do AFTER increment)
            counter_snap = docRef_counter.get(transaction=transaction)
            count = counter_snap.get('count', 0)
            
            # 3. Handle the list (atomic update)
            transaction.update(docRef_list, {
                'data': ArrayUnion([new_entry])
            })
            
            # 4. Conditional logic
            list_coinSide = None
            if count == 7:
                list_snap = docRef_list.get(transaction=transaction)
                list_coinSide = list_snap.get('data', [])
            
            return list_coinSide
        
        return update_in_transaction(transaction, docRef_counter, docRef_list, new_entry)
    
    except Exception as e:
        print(f"Transaction failed: {e}")
        return None

# Example usage:
new_entry = {'coin': 'BTCUSDT', 'side': 'long'}
result = run_transaction(new_entry)
if result is not None:
    print("Retrieved list when count was 7:", result)