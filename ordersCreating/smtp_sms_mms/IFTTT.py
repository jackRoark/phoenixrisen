import requests

# # url = "https://maker.ifttt.com/trigger/hello_world_sms/json/with/key/your_key"
# url = "https://maker.ifttt.com/trigger/GTE7/json/with/key/WuCCAeXtwBRSnOx5aLQqv"
# payload = {"timeName": "250429_0830", "qty": "37"}
# headers = {"Content-Type": "application/json"}

# response = requests.post(url, json=payload, headers=headers)
# print(response.status_code, response.text)



headers = {"Content-Type": "text/plain"}
url = "https://maker.ifttt.com/trigger/no_json/with/key/WuCCAeXtwBRSnOx5aLQqv?value1=250429_0830&value2=526"
response = requests.post(url, headers=headers)
print(response.status_code, response.text)
