# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# main.py in fp-receive-triggered/functions/main.py
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$

from firebase_functions.firestore_fn import (
  on_document_updated,
  Event,
  Change,
  DocumentSnapshot,
)
from google.cloud import tasks_v2

def create_task(project, location, queue, payload, url):
    client = tasks_v2.CloudTasksClient()
    parent = client.queue_path(project, location, queue)
    task = {
        "http_request": {
            "http_method": tasks_v2.HttpMethod.POST,
            "url": url,
            "body": payload
        }
    }
    response = client.create_task(parent=parent, task=task)
    print(f"$$--fn_receiveTriggered::Created task {response.name} for {queue}")
    return response

@on_document_updated(document="orderDicts/{documentID}")
def fn_receiveTriggered(event: Event[Change[DocumentSnapshot]]) -> None:
    try:
        new_value = event.data.after.to_dict()
        old_value = event.data.before.to_dict()
        timeName  = event.params['documentID']
        
        list_orderDicts    = new_value['data']
        dict_lastOrderDict = list_orderDicts[-1]
        list_lastOrderDict = [dict_lastOrderDict]

        print(f"""$$--fn_receiveTriggered::{timeName}
$$--fn_receiveTriggered::len:::{len(list_orderDicts)}
$$--fn_receiveTriggered::all:::{list_orderDicts}
$$--fn_receiveTriggered::last::{list_lastOrderDict}"""
              )

    except Exception as e:
        print(f"$$--fn_receiveTriggered::Error in Firestore function: {e}")
