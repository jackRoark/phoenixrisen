from google.cloud import storage
import json


# counterTxt (ordersCreating\gcf_counterTxtFile\main.py)
day             = '250113'
time            = '1940'
bucketName      = 'bn-counter-txt-files'
fileNameCoins   = 'coins_' + day + '_' + time + '.txt'

print(fileNameCoins)

storageClient   = storage.Client()
bucketObj       = storageClient.bucket(bucketName)
blobObj_coins   = bucketObj.blob(fileNameCoins)

jsonStr__list_of_lists = blobObj_coins.download_as_text()
# string to list
list_of_lists = json.loads(jsonStr__list_of_lists) 
# check len of list_of_lists (before ammending)
counter = 1
for order in list_of_lists:
    side, coin = order
    print(counter, side, coin)
    counter += 1