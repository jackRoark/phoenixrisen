from google.cloud import firestore
db = firestore.Client()

def save_hourly_data(request):
    # Parse the request to get name-value pair and timestamp
    request_json = request.get_json()
    if not request_json or 'name' not in request_json or 'value' not in request_json or 'timestamp' not in request_json:
        return "Invalid input. Provide 'name', 'value', and 'timestamp' in the request body.", 400

    name = request_json['name']
    value = request_json['value']
    timestamp = request_json['timestamp']  # Format: "YYYY-MM-DD HH"

    # Extract the hour key from the timestamp
    hour_key = timestamp.replace(" ", "-")  # Example: "2023-01-01-01"

    # Reference to the Firestore document
    doc_ref = db.collection('hourly_data').document(hour_key)

    # Use Firestore's array_union to append the new name-value pair
    doc_ref.set({'data': firestore.ArrayUnion([{'name': name, 'value': value}])}, merge=True)

    return f"Data for {name}:{value} added to hour {hour_key}.", 200


def get_hourly_data(request):
    # Parse the request to get the hour for retrieval
    request_json = request.get_json()
    if not request_json or 'timestamp' not in request_json:
        return "Invalid input. Provide 'timestamp' in the request body.", 400

    timestamp = request_json['timestamp']  # Format: "YYYY-MM-DD HH"
    hour_key = timestamp.replace(" ", "-")  # Example: "2023-01-01-01"

    # Reference to the Firestore document
    doc_ref = db.collection('hourly_data').document(hour_key)
    doc = doc_ref.get()

    if not doc.exists:
        return f"No data found for hour {hour_key}.", 404

    # Retrieve and return the data array
    data = doc.to_dict().get('data', [])
    return {"hour": hour_key, "data": data}, 200










# doc_ref = db.collection('hourly_data').document(hour_key)
# doc_ref.set({'data': firestore.ArrayUnion([{'name': name, 'value': value}])}, merge=True)
