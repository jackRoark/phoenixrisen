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
import requests
import smtplib
from email.mime.text import MIMEText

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
    Enqueue a """"separate"""" Cloud Task for each key-value pair.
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

def send_sms_email(subject_f):
    # Replace with your phone number and carrier's SMS gateway
    sms_address   = "16179708111@tmomail.net"  # for moto 617 text shostakovich
    email_address = "tbilbao@gmail.com"        # for samsung gmail shoenberg

    msg = MIMEText("🚨 Your condition was triggered! at least 7 hit!")
    msg["Subject"] = subject_f  # Subject is usually ignored in SMS-->not for me
    msg["From"] = "trader@phoenixrisen.com"
    msg["To"] = sms_address + ',' + email_address

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login("trader@phoenixrisen.com", "gtnmipopqyllwpyr")
        result = server.send_message(msg)
        print(f"$$--fn_receiveTriggered::sent_trader::result::{result}::{subject_f}")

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
            # ifttt-------------------------------------------------------------
            headers = {"Content-Type": "text/plain"}
            url = f'https://maker.ifttt.com/trigger/no_json/with/key/WuCCAeXtwBRSnOx5aLQqv?value1={timeName}'
            response = requests.post(url, headers=headers)
            print(f"$$--fn_receiveTriggered::sent_ifttt:::{response.status_code, response.text}")
            # trader gmail------------------------------------------------------
            send_sms_email(timeName)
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

# params for create_task, common to all -------------------------------------------------------------
project_id = "pid--mothers-day"
location   = "us-central1"
# params for create_task, placeOrderLoop-specific --------------------------------------------
queue_name = "queue--place-order-loop"
url        = "https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--place-order-loop"
    
# list_orderDicts    = new_value['data'] # list of coin/side dict pairs
# TURN ON ACCEPTING FIRST!!!!!!!!!!!!!!!!
# TURN ON ACCEPTING FIRST!!!!!!!!!!!!!!!!
# TURN ON ACCEPTING FIRST!!!!!!!!!!!!!!!!
# TURN ON ACCEPTING FIRST!!!!!!!!!!!!!!!!
# TURN ON ACCEPTING FIRST!!!!!!!!!!!!!!!!
list_orderDicts = [
  {"tp": "0.048205008", "close": "0.04759", "coin": "ACTUSDT", "side": "short"},
  {"tp": "0.115299", "close": "0.1138", "coin": "AEVOUSDT", "side": "short"},
  {"tp": "0.015921288", "close": "0.01571", "coin": "ALPHAUSDT", "side": "short"},
  {"tp": "0.46731186", "close": "0.4577", "coin": "ARBUSDT", "side": "short"},
  {"tp": "4.9207608", "close": "4.873", "coin": "ATOMUSDT", "side": "short"},
  {"tp": "0.10657638", "close": "0.1049", "coin": "BAKEUSDT", "side": "short"},
  {"tp": "3.25223388", "close": "3.1326", "coin": "CAKEUSDT", "side": "short"},
  {"tp": "0.106285626", "close": "0.10506", "coin": "CGPTUSDT", "side": "short"},
  {"tp": "0.062151174", "close": "0.0614", "coin": "COTIUSDT", "side": "short"},
  {"tp": "0.08341632", "close": "0.0825", "coin": "ENJUSDT", "side": "short"},
  {"tp": "0.05233572", "close": "0.0517", "coin": "GMTUSDT", "side": "short"},
  {"tp": "0.17866332", "close": "0.1769", "coin": "LUNA2USDT", "side": "short"},
  {"tp": "0.0000648582", "close": "0.00006425", "coin": "LUNCUSDT", "side": "short"},
  {"tp": "0.06536952", "close": "0.064", "coin": "MBOXUSDT", "side": "short"},
  {"tp": "3.0017844", "close": "2.947", "coin": "NEARUSDT", "side": "short"},
  {"tp": "0.08141112", "close": "0.0798", "coin": "NFPUSDT", "side": "short"},
  {"tp": "9.2750526", "close": "9.16", "coin": "NMRUSDT", "side": "short"},
  {"tp": "0.012412188", "close": "0.01219", "coin": "ONEUSDT", "side": "short"},
  {"tp": "0.06125886", "close": "0.0607", "coin": "RAREUSDT", "side": "short"},
  {"tp": "0.03849984", "close": "0.03797", "coin": "VANRYUSDT", "side": "short"},
  {"tp": "0.18568152", "close": "0.1836", "coin": "YGGUSDT", "side": "short"},
  {"tp": "0.0000479243", "close": "0.0000468", "coin": "u1000SATSUSDT", "side": "short"},
]

# now we're sending a list of dicts first, to break up individually
enqueue_individual_tasks(project_id, location, queue_name, list_orderDicts, url)
print('TURN OFF ACCEPTING NOW', '#'*40)
print('UNCOMMENT "TURN OFF ACCEPTING NOW"', '#'*40)

import datetime
print(f'len(list_orderDicts)::[{len(list_orderDicts)}] local time now::{datetime.datetime.now()}')