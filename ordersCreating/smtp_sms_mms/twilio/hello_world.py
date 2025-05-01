# from twilio.rest import Client
# account_sid = 'AC35440b63fc00bc0420c37c02593580aa'
# auth_token = '818aeab8c7707346448f6d6c02e6b12a'
# client = Client(account_sid, auth_token)
# message = client.messages.create(
#     to='14808186691',
#     from_='+18777804236',
#     body='lorem body ispum'
# )
# print(message.sid)

from twilio.rest import Client
account_sid = 'AC35440b63fc00bc0420c37c02593580aa'
auth_token = '818aeab8c7707346448f6d6c02e6b12a'
client = Client(account_sid, auth_token)
message = client.messages.create(
  from_='+18668023689',
  body='250429_0210 [121]',
  to='+14808186691'
)
print(message.sid)
