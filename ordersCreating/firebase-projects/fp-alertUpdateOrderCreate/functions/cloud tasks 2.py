#################################################
# just notes
#################################################
import google.cloud.tasks_v2
import os

# Replace with your Cloud Tasks queue details
PROJECT_ID = os.environ.get("PROJECT_ID")
LOCATION = os.environ.get("LOCATION")
QUEUE_NAME = os.environ.get("QUEUE_NAME")

# Replace with the URLs of your GCF2 and GCF3
GCF2_URL = os.environ.get("GCF2_URL")
GCF3_URL = os.environ.get("GCF3_URL")

def trigger_gcf2_and_gcf3(data, context):
    """Triggers GCF2 and GCF3 concurrently using Cloud Tasks."""

    client = tasks_v2.CloudTasksClient()
    parent = client.queue_path(PROJECT_ID, LOCATION, QUEUE_NAME)

    # Create a Cloud Task for GCF2
    task2 = {
        "http_request": {
            "http_method": tasks_v2.HttpMethod.POST,
            "url": GCF2_URL,
            "headers": {"Content-type": "application/json"},
            "body": json.dumps(data).encode(),  # Pass the data to GCF2
        }
    }
    response2 = client.create_task(request={"parent": parent, "task": task2})
    print(f"Created task for GCF2: {response2.name}")

    # Create a Cloud Task for GCF3
    task3 = {
        "http_request": {
            "http_method": tasks_v2.HttpMethod.POST,
            "url": GCF3_URL,
            "headers": {"Content-type": "application/json"},
            "body": json.dumps(data).encode(),  # Pass the data to GCF3
        }
    }
    response3 = client.create_task(request={"parent": parent, "task": task3})
    print(f"Created task for GCF3: {response3.name}")

    return "GCF2 and GCF3 triggered concurrently"


# Example usage within your Firestore-triggered function (GCF1)
from firebase_functions import firestore_fn, https_fn
from firebase_admin import initialize_app
import json

initialize_app()

@firestore_fn.on_document_updated(
    document="orderDicts/{orderId}",
    region="us-central1",  # Make sure this matches your function's region
    database="(default)",
)
def onorderdictsupdated(event: firestore_fn.Event[firestore_fn.DocumentSnapshot]) -> None:
    """
    This function will be executed when a document is updated
    in the Firestore collection "orderDicts".
    """
    # Get an object representing the document
    # e.g.
    #   {"name": "Marie", "age": 66}
    document = event.data.after
    document_data = document.to_dict()

    # Trigger GCF2 and GCF3 concurrently
    trigger_gcf2_and_gcf3(document_data, None) # Pass the data to the Cloud Tasks

    # Access a particular field
    # name = document_data.get("name")

    # Print the data to the logs
    print(f"data::{document_data}")
