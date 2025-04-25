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
import json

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
    print(f"$$--fn_receiveTriggered::Created task::name::{response.name}")
    # response.http_request 
    # response.http_request.http_method 
    # response.http_request.url 
    # response.schedule_time 
    # response.create_time                          most/all of these won't be
    # response.dispatch_deadline                    available yet, and by the 
    # response.dispatch_count                       time you go check, they're
    # response.response_count                       gone
    # response.first_attempt 
    # response.last_attempt 
    # response.app_engine_http_request

    return response

# https://x.com/i/grok?conversation=1914375481941508258
def enqueue_individual_tasks(project, location, queue, key_value_pairs, url):
    """
    Enqueue a separate Cloud Task for each key-value pair.
    """
    for pair in key_value_pairs:
        try:
            payload_listPair= [pair] # single dict, like dict_new, in list
            # this is the format placeOrderLoop is expecting: {"list_toSend": [{'side': 'long', 'coin': 'btcusdt'}]}
            payload_dict    = {"list_toSend": payload_listPair} 
            payload_str     = json.dumps(payload_dict)
            payload_encoded = payload_str.encode()
            create_task(project, location, queue, payload_encoded, url)

        except Exception as e:
            print(f"$$--enqueue_individual_tasks::Failed to enqueue task for pair {pair}: {e}")
            
@on_document_updated(document="orderDicts/{documentID}")
def fn_receiveTriggered(event: Event[Change[DocumentSnapshot]]) -> None:
    try:
        new_value = event.data.after.to_dict()
        old_value = event.data.before.to_dict()
        timeName  = event.params['documentID']
        
        list_orderDicts    = new_value['data'] # list of coin/side dict pairs
        dict_lastOrderDict = list_orderDicts[-1]  # the last coin/side dict pair
        list_lastOrderDict = [dict_lastOrderDict] # the last coin/side dict pair, in a list
        len_listOrderDicts = len(list_orderDicts)
        print(f'$$--fn_receiveTriggered::{timeName}[{len_listOrderDicts}]')

        # params for create_task, common to all -------------------------------------------------------------
        project_id = "pid--mothers-day"
        location   = "us-central1"
        # params for create_task, placeOrderLoop-specific --------------------------------------------
        queue_name = "queue--place-order-loop"
        url        = "https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--place-order-loop"
        
        if len_listOrderDicts < 7:
            # do nothing yet
            # print('watchTV')
            pass
        elif len_listOrderDicts == 7:
            ## params for this specific condition--------------------------------
            ## payload_dict    = {"list_toSend": list_orderDicts} # the whole list
            ## payload_str     = json.dumps(payload_dict)
            ## payload_encoded = payload_str.encode()
            ## create_task(project_id, location, queue_name, payload_encoded, url)
            # now we're sending a list of dicts first, to break up individually
            enqueue_individual_tasks(project_id, location, queue_name, list_orderDicts, url)
        elif len_listOrderDicts <= 30:
            # params for this specific condition--------------------------------
            payload_dict    = {"list_toSend": list_lastOrderDict} # just the last
            payload_str     = json.dumps(payload_dict)
            payload_encoded = payload_str.encode()
            create_task(project_id, location, queue_name, payload_encoded, url)
        else:
            # print('over 30')
            pass
        

    except Exception as e:
        print(f"$$--fn_receiveTriggered::Error::::::{e}")
        print(f"$$--fn_receiveTriggered::new_value::{new_value}")
