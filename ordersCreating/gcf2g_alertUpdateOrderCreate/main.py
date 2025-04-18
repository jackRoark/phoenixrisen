#################################################
# run local for testing, don't deploy like this
#################################################
from google.cloud import tasks_v2
import json

def create_task(project, location, queue, payload, url):
    """Creates a Cloud Tasks task."""

    # Create a client.
    client = tasks_v2.CloudTasksClient()

    # Construct the fully qualified queue name.
    parent = client.queue_path(project, location, queue)

    # Construct the request body.
    task = {
        "http_request": {  # Specify the type of request.
            "http_method": tasks_v2.HttpMethod.POST,
            "url": url,
        }
    }
    if payload is not None:
        # The API expects a payload of type bytes.
        # converted_payload = payload.encode()
        converted_payload = payload # (I already enccoded it below)

        # Add the payload to the request.
        task["http_request"]["body"] = converted_payload

    # Use the client to build and send the task.
    response = client.create_task(parent=parent, task=task)

    print("Created task {}".format(response.name))
    return response

# Example Usage (replace with your actual values)
project_id = "pid--mothers-day"
location   = "us-central1"
queue_name = "queue--append-either"
# tv_alert = '{"ticker":"PHEMEX:AVAXUSDT.P","side":"long","thisTimeBarClose":"2025.04.16 00:01:00"}'
payload_dict = {
    "docRefPath" : "orderDicts/240416_0002",
    "dict_new"   : {'side': 'short', 'coin': 'DOGEUSDT'}
}
payload_str     = json.dumps(payload_dict)
payload_encoded = payload_str.encode()

url = "https://us-central1-pid--mothers-day.cloudfunctions.net/hello_world"

create_task(project_id, location, queue_name, payload_encoded, url)
