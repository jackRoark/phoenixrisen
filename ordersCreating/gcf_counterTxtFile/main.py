from google.cloud import storage

def fn_counterTxtFile(request):

    # group the hits by timestamp
    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  

    bucketName  = 'bn-counterTxtFile'
    timeName    = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]
    fileName    = 'counter_' + timeName + '.txt'

    storageClient = storage.Client()
    bucketObj     = storageClient.bucketObj(bucketName)
    blobObj       = bucketObj.blob(fileName)

    # bucket check
    if not bucketObj.exists():
        bucket.create()
        print(f'Bucket {bucketName} created.')
    else:
        print(f'Bucket {bucketName} already exists.')

    # file check
    blobObj = bucketObj.blob(fileName)
    if not blobObj.exists():
        blobObj.upload_from_string('0')
        fileContent = blobObj.download_as_text()
        print(f'File {fileName} created and written with fileContent: "{fileContent}".')
    else:
        fileContent = blobObj.download_as_text()
        int_counter = int(fileContent) + 1
        blobObj.upload_from_string(str(int_counter))

        fileContent2 = blobObj.download_as_text()

        print(f'File {fileName} already exists; {fileContent} was updated to: {fileContent2}.')
        file_content = blobObj.download_as_text()
        return int(file_content)
