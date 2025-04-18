# onenote:coding-trading_/highest,counterTxt
from google.cloud import storage
import json

def fn_counterTxtFile(request):
    jsonFromTV = request.get_json()

    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  
    timeName        = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]
    tv_side         = jsonFromTV.get("side")  
    tv_ticker       = jsonFromTV.get("ticker")

    bucketName      = 'bn-counter-txt-files'
    fileNameCoins   = 'coins_' + timeName + '.txt'
    
    storageClient   = storage.Client()
    bucketObj       = storageClient.bucket(bucketName)
    blobObj_coins   = bucketObj.blob(fileNameCoins)
    
    list_new       = [tv_side, tv_ticker]
    
    list_orders = []
    preLen = 0
        
    if not blobObj_coins.exists():
        list_of_lists = []
        # add the new; convert to str; upload
        list_of_lists.append(list_new)
        jsonStr__list_of_lists = json.dumps(list_of_lists)
        blobObj_coins.upload_from_string(jsonStr__list_of_lists)
    else:
        jsonStr__list_of_lists = blobObj_coins.download_as_text()
        # string to list
        list_of_lists = json.loads(jsonStr__list_of_lists) 
        # check len of list_of_lists (before ammending)
        preLen = len(list_of_lists)
        if preLen < 6:
            # add the new; convert to str; upload
            list_of_lists.append(list_new)
            jsonStr__list_of_lists = json.dumps(list_of_lists)
            blobObj_coins.upload_from_string(jsonStr__list_of_lists)
        elif preLen == 6:
            # add the new; convert to str; upload
            list_of_lists.append(list_new)
            jsonStr__list_of_lists = json.dumps(list_of_lists)
            blobObj_coins.upload_from_string(jsonStr__list_of_lists)
            list_orders = list_of_lists
        elif preLen > 6:
            # it's just the new for ordering
            list_of_one = []
            list_of_one.append(list_new)
            list_orders = list_of_one 
            # add the new; convert to str; upload
            # no need to keep adding now but gonna keep record for now
            list_of_lists.append(list_new)
            jsonStr__list_of_lists = json.dumps(list_of_lists)
            blobObj_coins.upload_from_string(jsonStr__list_of_lists)
    
    return f'''
preLen::{preLen} \n
list_of_lists::{list_of_lists} \n
postLen::{len(list_of_lists)} \n
list_orders::{list_orders} \n
len(list_orders)::{len(list_orders)} \n
            '''