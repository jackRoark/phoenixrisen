from google.cloud import storage

def fn_counterTxtFile(request):
    jsonFromTV = request.get_json()   

    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  
    timeName        = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]

    bucketName  = 'bn-counter-txt-files'
    fileName    = 'counter_' + timeName + '.txt'
    message     = timeName
    
    storageClient = storage.Client()
    bucketObj     = storageClient.bucket(bucketName)
    blobObj       = bucketObj.blob(fileName)
        
    # file check
    blobObj = bucketObj.blob(fileName)
    if not blobObj.exists():
        blobObj.upload_from_string('0')
    else:
        fileContent = blobObj.download_as_text()
        int_counter = int(fileContent) + 1
        blobObj.upload_from_string(str(int_counter))
        
    fileContent = blobObj.download_as_text()
    return fileContent