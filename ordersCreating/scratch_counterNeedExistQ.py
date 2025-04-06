
from google.cloud import firestore
db = firestore.Client()

# timeName = 'test_document' 

# counter_ref = db.collection('counters').document('test_document')
# counter_ref.set({'count': firestore.Increment(1)}, merge=True)
# count = counter_ref.get().to_dict()['count']
# for _ in range(5):print(count)



# demonstrated that I get:

# 1
# 2
# 3
# 4
# 5

# with this:
    
counter_ref = db.collection('counters').document('test_document7_NOmerge')
for _ in range(5):
    counter_ref.set({'count': firestore.Increment(1)})
    count = counter_ref.get().to_dict()['count']
    print(count)
    

# on docs that don't initially exist:
# set and Increment(1) with merge=True:
# 1
# 2
# 3
# 4
# 5

# set and Increment(1) withOUT merge=True:
# 1
# 1
# 1
# 1
# 1
