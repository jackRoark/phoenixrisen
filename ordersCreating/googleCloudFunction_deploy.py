this is done from cli, so see onenote:cloud function let's go--gcloud

# no!
gcloud functions deploy fn--receiveTV-insertFirestore ^
--runtime python38 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=displayTVvars ^
--region asia-southeast1

# no!
gcloud functions delete fn--receiveTV-insertFirestore ^
--region us-east1

# no!
gcloud functions describe fn--receiveTV-insertFirestore ^
--region asia-southeast1

availableMemoryMb: 256
buildId: cf59e532-e536-4c53-b51e-a48ee68efe0e
buildName: projects/672689773022/locations/asia-southeast1/builds/cf59e532-e536-4c53-b51e-a48ee68efe0e
dockerRegistry: CONTAINER_REGISTRY
entryPoint: displayTVvars
httpsTrigger:
  securityLevel: SECURE_OPTIONAL
  url: https://asia-southeast1-pn--log-tv-alerts.cloudfunctions.net/fn--receiveTV-insertFirestore

ingressSettings: ALLOW_ALL
labels:
  deployment-tool: cli-gcloud
maxInstances: 3000
name: projects/pn--log-tv-alerts/locations/asia-southeast1/functions/fn--receiveTV-insertFirestore
runtime: python38
serviceAccountEmail: pn--log-tv-alerts@appspot.gserviceaccount.com
sourceUploadUrl: https://storage.googleapis.com/uploads-604765814603.asia-southeast1.cloudfunctions.appspot.com/6e498d89-8961-4b57-921c-033d745a1758.zip
status: ACTIVE
timeout: 60s
updateTime: '2022-05-07T12:21:52.799Z'
versionId: '17'



D:\_\gitRepos\phoenixRisen\ordersCreating\googleCloudFunctions>gcloud config list
[accessibility]
screen_reader = False
[compute]
region = europe-west3
zone = europe-west3-c
[core]
account = trader@buyhardwaresupplies.com
disable_usage_reporting = True
project = pn--log-tv-alerts

Your active configuration is: [default]

gcloud functions deploy fn--receiveTV-insertFirestore ^
--runtime python38 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=displayTVvars ^
--region us-east1

gcloud functions describe fn--receiveTV-insertFirestore ^
--region europe-west3

D:\_\gitRepos\phoenixRisen\ordersCreating\googleCloudFunctions>gcloud functions describe fn--receiveTV-insertFirestore ^
More? --region europe-west3
availableMemoryMb: 256
buildId: f7211ca8-4b52-4e16-88ba-8b5c2b6fff34
buildName: projects/672689773022/locations/europe-west3/builds/f7211ca8-4b52-4e16-88ba-8b5c2b6fff34
dockerRegistry: CONTAINER_REGISTRY
entryPoint: displayTVvars
httpsTrigger:
  securityLevel: SECURE_ALWAYS
  url: https://europe-west3-pn--log-tv-alerts.cloudfunctions.net/fn--receiveTV-insertFirestore
ingressSettings: ALLOW_ALL
labels:
  deployment-tool: cli-gcloud
name: projects/pn--log-tv-alerts/locations/europe-west3/functions/fn--receiveTV-insertFirestore
runtime: python38
serviceAccountEmail: pn--log-tv-alerts@appspot.gserviceaccount.com
sourceUploadUrl: https://storage.googleapis.com/uploads-902923211689.europe-west3.cloudfunctions.appspot.com/325166cb-ecae-4383-a9bd-3d9bb33dd528.zip
status: ACTIVE
timeout: 60s
updateTime: '2022-05-07T15:02:25.252Z'
versionId: '1'

---- gcloud config -------------------------------------------------------------
https://cloud.google.com/sdk/gcloud/reference/config/set
gcloud config set project pn--phemex-cloud-functions
gcloud config set compute/zone   us-east1
gcloud config set compute/region us-east1-b
gcloud config get project (that's it--return default project)
--------------------------------------------------------------------------------
---- gcloud function deploy ---{***remember to always cd to correct dir***}----- <<=========================
gcloud functions deploy gcf--mothers-day ^
--runtime python39 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_orderCreate_response
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
---- gcloud function deploy ---{***remember to always cd to correct dir***}----- <<=========================
gcloud functions deploy gcf--eins-b ^
--runtime python39 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_orderCreate_response
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
---- gcloud function deploy ---{***remember to always cd to correct dir***}----- <<=========================
gcloud functions deploy gcf--eins ^
--runtime python39 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_orderCreate_response
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
---- gcloud function deploy ---{***remember to always cd to correct dir***}----- <<=========================
gcloud functions deploy gcf--aroonHTFs ^
--runtime python39 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_orderCreate_response
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
---- gcloud function deploy ---{***remember to always cd to correct dir***}----- <<=========================
gcloud functions deploy gcf--aroonHTFs_v2 ^
--runtime python39 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_orderCreate_response
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
---- gcloud function deploy ---{***remember to always cd to correct dir***}----- <<=========================
gcloud functions deploy gcf--aroon_v3 ^
--runtime python39 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_orderCreate_response
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
---- gcloud function deploy ---{***remember to always cd to correct dir***}----- <<=========================
gcloud functions deploy gcf--highest2-8 ^
--runtime python39 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_orderCreate_response
--------------------------------------------------------------------------------
#region: foo


^

fuck this, it's default in gcloud config and it's fucking shit up: ^
--region us-central1 ^
--project pn--mothers-day

wait me try something first. 
switch to this project in config
(no region change (yet))
gcloud functions deploy gcf--confirming-steps ^
--runtime python39 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_confirmingSteps
              fn_confirmingSteps


 ^
--project pn--tv-ccxt-firebase-phemex
--------------------------------------------------------------------------------

# so when trigger_processor gets called because a trigger-event occured on trigger-resource, isn't there a chance that trigger_process will get stale data when it gets around to retrieve date from trigger-resource?


#endregion

2ndGen
if I have a GCF that I currently deploy like this:

gcloud functions deploy gcf--aroon_v3 ^
--runtime python39 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_orderCreate_response

but need to move it to 2nd Gen AND have it trigger when a doc in this collection is updated:

doc_ref = db.collection('orderDicts').document('some_newly_updated_doc')

...how would the windows cmd string look?


gcloud functions deploy gcf2g--aroon_v3 ^
--runtime python39 ^
--trigger-event providers/cloud.firestore/eventTypes/document.update ^
--trigger-resource "projects/your-project-id/databases/(default)/documents/orderDicts" ^
--entry-point=fn_orderCreate_response ^
--platform=functions-v2 ^
--allow-unauthenticated

# <!-- --trigger-resource "projects/your-project-id/databases/(default)/documents/orderDicts/some_newly_updated_doc" ^ -->

gcf2g--alert-receive
    if not prefered no 'p'
    if prefered yes 'p'
    gcf2g--alert-update-list
        triggers this: gcf2g--alert-order-create


gcloud functions deploy gcf2g--alert-order-create ^
--runtime python39 ^
--trigger-event providers/cloud.firestore/eventTypes/document.update ^
--trigger-event-filters
--trigger-resource "projects/pid--mothers-day/databases/(default)/documents/orderDicts" ^
--entry-point=fn_printTest ^
--gen2 ^
--allow-unauthenticated

gcloud functions deploy gcf2g--alert-order-create ^
--runtime python39 ^
--trigger-event-filters="type=google.cloud.firestore.document.v1.written" ^
--trigger-event-filters="database=(default)" ^
--trigger-event-filters-path-pattern="document=orderDicts/{documentId}" ^
--entry-point=fn_printTest ^
--gen2 ^
--allow-unauthenticated ^
--region=us-central1
gcloud functions deploy gcf2g--alert-order-create ^
--runtime python39 ^
--trigger-event-filters="type=google.cloud.firestore.document.v1.written" ^
--trigger-event-filters="database=(default)" ^
--trigger-event-filters-path-pattern="document=orderDicts/{documentId}" ^
--entry-point=fn_printTest ^
--gen2 ^
--region=us-central1 ^
--allow-unauthenticated ^
--verbosity=debug
---------------------------------------------------------------
gcloud functions deploy gcf2g--alert-order-create ^
--runtime python311 ^
--trigger-event-filters="type=google.cloud.firestore.document.v1.written" ^
--trigger-event-filters="database=(default)" ^
--trigger-event-filters-path-pattern="document=orderDicts/{documentId}" ^
--entry-point=fn_printTest ^
--gen2 ^
--region=us-central1 ^
--trigger-location=nam5 ^
--allow-unauthenticated ^
--timeout=540s ^
--memory=512Mi
-----------------------------------------------------------------
 ^
--min-instances=0 ^
--max-instances=3 ^
--set-env-vars=PYTHONUNBUFFERED=TRUE
# --verbosity=debug

  
gcloud functions deploy your-function-name ^
  --gen2 ^
  --runtime=python311 ^
  --region=us-central1 ^
  --entry-point=fn_printTest ^
  --trigger-event-filters="type=google.cloud.firestore.document.v1.written" ^
  --trigger-resource-filters="database=(default),collection=orderDicts" ^
  --timeout=540s
  
gcloud functions deploy fn_printTest ^
  --gen2 ^
  --runtime=python310 ^
  --trigger-event-filters="type=google.cloud.firestore.document.v1.written" ^
  --trigger-resource-filters="database=(default),collection=orderDicts" ^
  --region=us-central1 ^
  --memory=512MB
---------------------------------------------------------------
gcloud functions deploy gcf2g--alert-order-create ^
--runtime python311 ^
--trigger-http ^
--entry-point=fn_orderCreate_response ^
--gen2 ^
--region=us-central1 ^
--allow-unauthenticated ^
--timeout=540s ^
--memory=512Mi ^
--source D:\_\gitRepos\phoenixRisen\ordersCreating\gcf2g_alertUpdateOrderCreate




--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
---- gcloud function deploy ---{***remember to always cd to correct dir***}----- <<=========================
gcloud functions deploy gcf--append-either ^
--runtime python311 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_appendEither
--------------------------------------------------------------------------------
---- gcloud function deploy ---{***remember to always cd to correct dir***}----- <<=========================
gcloud functions deploy gcf--place-order-loop ^
--runtime python311 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn_placeOrderLoop
--------------------------------------------------------------------------------
---- gcloud function deploy ---{***remember to always cd to correct dir***}----- <<=========================
gcloud functions deploy gcf--alert-receive ^
--runtime python311 ^
--trigger-http ^
--allow-unauthenticated ^
--entry-point=fn__alert_receive
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------

goto deploy_all.bat