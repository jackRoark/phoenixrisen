D:\_\gitRepos\phoenixRisen\ordersCreating\gfc_mothersDay>gcloud functions deploy gcf--mothers-day ^
More? --runtime python39 ^
More? --trigger-http ^
More? --allow-unauthenticated ^
More? --entry-point=fn_orderCreate_response
Deploying function (may take a while - up to 2 minutes).../
For Cloud Build Logs, visit: https://console.cloud.google.com/cloud-build/builds;region=us-central1/cddb4ce4-8668-47d1-931a-f7e4240d702b?project=573914491518
Deploying function (may take a while - up to 2 minutes)...done.
availableMemoryMb: 256
buildId: cddb4ce4-8668-47d1-931a-f7e4240d702b
buildName: projects/573914491518/locations/us-central1/builds/cddb4ce4-8668-47d1-931a-f7e4240d702b
dockerRegistry: CONTAINER_REGISTRY
entryPoint: fn_orderCreate_response
httpsTrigger:
  securityLevel: SECURE_OPTIONAL
  url: https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--mothers-day
ingressSettings: ALLOW_ALL
labels:
  deployment-tool: cli-gcloud
name: projects/pid--mothers-day/locations/us-central1/functions/gcf--mothers-day
runtime: python39
serviceAccountEmail: pid--mothers-day@appspot.gserviceaccount.com
sourceUploadUrl: https://storage.googleapis.com/uploads-897527497054.us-central1.cloudfunctions.appspot.com/9ce49b6a-cd87-4dd9-a8c2-13653e07b7cc.zip
status: ACTIVE
timeout: 60s
updateTime: '2022-05-09T17:47:58.986Z'
versionId: '5'

D:\_\gitRepos\phoenixRisen\ordersCreating\gfc_mothersDay>