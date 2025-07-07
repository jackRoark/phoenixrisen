# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# main.py in gcf_alertReceive
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
from fns_misc import fn_phemexSymbolFromTVsymbol
from google.cloud import firestore
db = firestore.Client()
from google.cloud import tasks_v2
import json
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
    # print("$$--alertReceived::Created task {}".format(response.name))
    print(f"$$--alertReceived::Created task {response.name}")
    return response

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

    # trader gmail------------------------------------------------------
    send_sms_email(timeName)
    
    # check if the coin exists in prefered to send to corresponding next step
    prefered_ref  = db.collection('preferedAvoid').document('prefered')
    dict_prefered = prefered_ref.get().to_dict()
    newCoinExistsInPrefered = dict_new['coin'] in dict_prefered['coins_prefered']
    
    # params for create_task, common to all -------------------------------------------------------------
    project_id = "pid--mothers-day"
    location   = "us-central1"

    payload_dict    = {"list_toSend": list_toSend}
    
    if newCoinExistsInPrefered:
        timeName += 'p' # p for prefered, not p.m.
        docRef_list_either = db.collection('orderDictsP').document(timeName)
        payload_dict['preferedIncoming'] = True
    else:
        docRef_list_either = db.collection('orderDicts').document(timeName)

    docRefPath = docRef_list_either.path
        
    # params for create_task, placeOrderLoop-specific --------------------------------------------
    queue_name      = "queue--place-order-loop"
    payload_str     = json.dumps(payload_dict)
    payload_encoded = payload_str.encode()
    url             = "https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--place-order-loop"

    create_task(project_id, location, queue_name, payload_encoded, url)
        
    # params for create_task, appendEither-specific --------------------------------------------
    queue_name      = "queue--append-either"
    payload_dict    = {"docRefPath": docRefPath, "dict_new": dict_new}
    payload_str     = json.dumps(payload_dict)
    payload_encoded = payload_str.encode()
    url             = "https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--append-either"
    create_task(project_id, location, queue_name, payload_encoded, url)
    
    return 'fn__alert_receive returned'
