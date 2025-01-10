from google.cloud import storage

def fn_counterTxtFile(request):
    jsonFromTV = request.get_json()   

    # group the hits by timestamp
    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  
    timeName        = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]

    bucketName  = 'bn-counter-txt-files'
    fileName    = 'counter_' + timeName + '.txt'
    message     = timeName
    
    storageClient = storage.Client()
    bucketObj     = storageClient.bucket(bucketName)
    blobObj       = bucketObj.blob(fileName)

    buckets = storageClient.list_buckets()
    counterB = 1
    for bucket in buckets:
        print(counterB, bucket.name)
        message = message + f'\n{counterB}--{bucket.name}' 
        counterB += 1

    # bucket check
    if not bucketObj.exists():
        bucketObj.create()
        print(f'Bucket {bucketName} created.')
        message = message + '\n' + 'created'
    else:
        print(f'Bucket {bucketName} already exists.')
        message = message + '\n' + 'already' 
        
    # # file check
    # blobObj = bucketObj.blob(fileName)
    # if not blobObj.exists():
    #     blobObj.upload_from_string('0')
    #     fileContent = blobObj.download_as_text()
    #     print(f'File {fileName} created and written with fileContent: "{fileContent}".')
    # else:
    #     fileContent = blobObj.download_as_text()
    #     int_counter = int(fileContent) + 1
    #     blobObj.upload_from_string(str(int_counter))

    #     fileContent2 = blobObj.download_as_text()

    #     print(f'File {fileName} already exists; {fileContent} was updated to: {fileContent2}.')
    #     file_content = blobObj.download_as_text()
    #     return int(file_content)

    return message