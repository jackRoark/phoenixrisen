#################################################
# just notes
#################################################
import firebase_admin
from firebase_admin import firestore
from google.cloud import tasks_v2
import json

# Replace with your Cloud Tasks queue details
PROJECT_ID = os.environ.get("PROJECT_ID")
LOCATION = os.environ.get("LOCATION")
QUEUE_NAME = os.environ.get("QUEUE_NAME")

# Replace with the URLs of your GCF2 and GCF3
GCF2_URL = os.environ.get("GCF2_URL")
GCF3_URL = os.environ.get("GCF3_URL")

def alert_handler(request):

    alert_data = request.get_json()

    # Create a Cloud Task
    client = tasks_v2.CloudTasksClient()
    parent = client.queue_path(PROJECT_ID, LOCATION, QUEUE_NAME)  # Replace with your values

    task = {
        "name": client.task_path(PROJECT_ID, LOCATION, QUEUE_NAME, alert_id),
        "http_request": {  # Specify the type of request.
            "http_method": tasks_v2.HttpMethod.POST,
            "url": f"YOUR_CLOUD_FUNCTION_URL/process_alert",  # URL of your Cloud Task function
            "headers": {"Content-type": "application/json"},
            "body": json.dumps({"alert_data": alert_data}).encode()
        },
    }
    response = client.create_task(request={"parent": parent, "task": task})
    print(f"Created task {response.name}")

    return "Alert received and task enqueued", 200
# --------------------------------------------------------------
# from google.cloud import tasks_v2
# import datetime
# import time


# def create_task(project, location, queue, payload, delay):
#     """Creates a Cloud Tasks task."""

#     # Create a client.
#     client = tasks_v2.CloudTasksClient()

#     # Construct the fully qualified queue name.
#     parent = client.queue_path(project, location, queue)

#     # Construct the request body.
#     task = {
#         "http_request": {  # Specify the type of request.
#             "http_method": tasks_v2.HttpMethod.POST,
#             "url": "YOUR_HTTP_ENDPOINT",  # Replace with your HTTP endpoint
#         }
#     }
#     if payload is not None:
#         # The API expects a payload of type bytes.
#         converted_payload = payload.encode()

#         # Add the payload to the request.
#         task["http_request"]["body"] = converted_payload

#     if delay:
#         # Convert "delay" from seconds to nanoseconds.
#         timestamp = time.time() + delay
#         timestamp = datetime.datetime.fromtimestamp(timestamp)
#         task["schedule_time"] = timestamp

#     # Use the client to build and send the task.
#     response = client.create_task(parent=parent, task=task)

#     print("Created task {}".format(response.name))
#     return response

# # Example Usage (replace with your actual values)
# project_id = "your-project-id"
# location = "us-central1"
# queue_name = "my-queue"
# payload = "Hello, Cloud Tasks!"
# delay_in_seconds = 10

# create_task(project_id, location, queue_name, payload, delay_in_seconds)
