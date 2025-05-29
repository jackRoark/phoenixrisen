# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# main.py in gcf_alertReceive
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
from fns_misc import fn_phemexSymbolFromTVsymbol
from google.cloud import firestore
db = firestore.Client()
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
    # print("$$--alertReceived::Created task {}".format(response.name))
    print(f"$$--alertReceived::Created task {response.name}")
    return response

def fn__alert_receive(request):
    # tradingview vars 
    jsonFromTV = request.get_json()   
    tv_ticker       = jsonFromTV.get("ticker")  
    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  
    tv_side         = jsonFromTV.get("side")  
    tv_tp           = jsonFromTV.get("tp")  
    tv_close        = jsonFromTV.get("close")  
    # build vars
    timeName      = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]
    symbol_phemex = fn_phemexSymbolFromTVsymbol(tv_ticker)
    dict_new      = {'side': tv_side, 'coin': symbol_phemex, 'tp': tv_tp, 'close': tv_close}
    list_toSend   = [dict_new]

    # check if the coin exists in prefered to send to corresponding next step
    prefered_ref  = db.collection('preferedAvoid').document('prefered')
    dict_prefered = prefered_ref.get().to_dict()
    newCoinExistsInPrefered = dict_new['coin'] in dict_prefered['coins_prefered']
    
    # params for create_task, common to all -------------------------------------------------------------
    project_id = "pid--mothers-day"
    location   = "us-central1"

    if newCoinExistsInPrefered:
        timeName += 'p' # p for prefered, not p.m.
        docRef_list_either = db.collection('orderDictsP').document(timeName)
        docRefPath = docRef_list_either.path
        
        # params for create_task, placeOrderLoop-specific --------------------------------------------
        queue_name      = "queue--place-order-loop"
        payload_dict    = {"list_toSend": list_toSend}
        # payload_dict['destination'] = 'prefered_' + queue_name
        payload_dict['preferedIncoming'] = True
        # still sending a dict but complex (dict, in a list, is a dict):
        # {'list_toSend': [{'side': 'long', 'coin': 'btcusdt'}], 'preferedIncoming': True}
        payload_str     = json.dumps(payload_dict)
        payload_encoded = payload_str.encode()
        url             = "https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--place-order-loop"

        create_task(project_id, location, queue_name, payload_encoded, url)
        
        # params for create_task, appendEither-specific --------------------------------------------
        queue_name      = "queue--append-either"
        payload_dict    = {"docRefPath": docRefPath, "dict_new": dict_new}
        # payload_dict['destination'] = 'prefered_' + queue_name
        # also still sending a dict but complex (dict, in a dict):
        # {'list_toSend': [{'side': 'long', 'coin': 'btcusdt'}], 'preferedIncoming': True}
        payload_str     = json.dumps(payload_dict)
        payload_encoded = payload_str.encode()
        url             = "https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--append-either"
        create_task(project_id, location, queue_name, payload_encoded, url)
    else:
        docRef_list_either = db.collection('orderDicts').document(timeName)
        docRefPath = docRef_list_either.path
        # params for create_task, appendEither-specific --------------------------------------------
        queue_name      = "queue--append-either"
        payload_dict    = {"docRefPath": docRefPath, "dict_new": dict_new}
        # payload_dict['destination'] = 'PRIMARY_' + queue_name
        payload_str     = json.dumps(payload_dict)
        payload_encoded = payload_str.encode()
        url             = "https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--append-either"
        create_task(project_id, location, queue_name, payload_encoded, url)
    
    return 'fn__alert_receive returned'
