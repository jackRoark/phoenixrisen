from google.cloud import firestore

# Initialize Firestore client
db = firestore.Client()
# Get all top-level collections
collections = db.collections()


print("Collections in your Firestore database:")
for collection in collections:
    print(collection.id)  # Print the collection name (ID)