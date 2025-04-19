#################################################
# run local for testing, don't deploy like this
#################################################
from google.cloud import tasks_v2
import json

def create_task(project, location, queue, payload, url):
    client = tasks_v2.CloudTasksClient()
    parent = client.queue_path(project, location, queue)
    task = {
        "http_request": {
            "http_method": tasks_v2.HttpMethod.POST,
            "url": url,
            "body": payload_encoded
        }
    }
    response = client.create_task(parent=parent, task=task)
    print("Created task {}".format(response.name))
    return response

# params for append-------------------------------------------------------------
project_id      = "pid--mothers-day"
location        = "us-central1"
queue_name      = "queue--append-either"
payload_dict    = {
                   "docRefPath" : "orderDicts/240416_0002",
                   "dict_new"   : {'side': 'short', 'coin': 'DOGEUSDT'}
                  }
payload_str     = json.dumps(payload_dict)
payload_encoded = payload_str.encode()
url             = "https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--append-either"


gcloud run services describe gcf--append-either --region us-central1 --format='value(status.url)'



gcloud run services describe --region us-central1 --format='value(status.url)' -- gcf--append-either




create_task(project_id, location, queue_name, payload_encoded, url)

for example, this is the url from gcloud run services list: https://gcf--append-either-573914491518.us-central1.run.app    
from deploy output we have these two:
serviceConfig: https://gcf--append-either-67ska4rolq-uc.a.run.app
url: https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--append-either

and these 3 from console Cloud Run Service details, under Networking tab, in the "Endpoints" preview section:
https://gcf--append-either-573914491518.us-central1.run.app
https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--append-either
https://gcf--append-either-67ska4rolq-uc.a.run.app
