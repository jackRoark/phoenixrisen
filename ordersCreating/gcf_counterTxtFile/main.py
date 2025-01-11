from google.cloud import storage
import json

def fn_counterTxtFile(request):
    jsonFromTV = request.get_json()

    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  
    timeName        = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]
    tv_side         = jsonFromTV.get("side")  
    tv_ticker       = jsonFromTV.get("ticker")

    bucketName      = 'bn-counter-txt-files'
    fileNameCounter = 'counter_' + timeName + '.txt'
    fileNameCoins   = 'coins_' + timeName + '.txt'
    
    storageClient   = storage.Client()
    bucketObj       = storageClient.bucket(bucketName)
    blobObj_counter = bucketObj.blob(fileNameCounter)
    blobObj_coins   = bucketObj.blob(fileNameCoins)
    
    # thisTuple       = f'({tv_side}, {tv_ticker})'
    thisTuple       = (tv_side, tv_ticker)
    # list_thisTuple  = [thisTuple]

    # counter file check DEPO
    # if not blobObj_counter.exists():
    #     blobObj_counter.upload_from_string('0')
    # else:
    #     fileContent = blobObj_counter.download_as_text()
    #     int_counter = int(fileContent) + 1
    #     blobObj_counter.upload_from_string(str(int_counter))
        
    # coins file check---------------------------------------------------
    if not blobObj_coins.exists():
        tuple_of_tuples = ()
    else:
        # fileContent          = blobObj_coins.download_as_text()
        # fileContent_appended = fileContent + ',' + thisTuple
        jsonStr__tuple_of_tuples = blobObj_coins.download_as_text()
        tuple_of_tuples          = tuple(json.loads(jsonStr__tuple_of_tuples))
    tuple_of_tuples = tuple_of_tuples + (thisTuple,) #comma turns it into tuple of tuples
    jsonStr__tuple_of_tuples = json.dumps(tuple_of_tuples) #file only takes strings
    blobObj_coins.upload_from_string(jsonStr__tuple_of_tuples)

    # fileContent_counter = blobObj_counter.download_as_text()
    fileContent_counter = len(tuple_of_tuples)
    fileContent_coins   = blobObj_coins.download_as_text()

    fileContent_both = f'{fileContent_counter}\n{fileContent_coins}'
    return fileContent_both