# ******************************************************
#  Option 2: Text Yourself via Email-to-SMS Gateway*****
# ******************************************************

import smtplib
from email.mime.text import MIMEText

# def send_sms():
#     # Replace with your phone number and carrier's SMS gateway
#     sms_address = "16179708111@tmomail.net"  # Verizon example
#     email_address = "tbilbao@gmail.com"  # Verizon example

#     msg = MIMEText("🚨 Your condition was triggered!")
#     msg["Subject"] = "this_subject"  # Subject is usually ignored in SMS
#     msg["From"] = "trader@phoenixrisen.com"
#     msg["To"] = sms_address + ',' + email_address

#     with smtplib.SMTP("smtp.gmail.com", 587) as server:
#         server.starttls()
#         server.login("trader@phoenixrisen.com", "gtnmipopqyllwpyr")
#         result = server.send_message(msg)
#         print("result::", result)

# send_sms()

timeName = '250430_2222'

def send_sms_email(subject_f):
    # Replace with your phone number and carrier's SMS gateway
    sms_address = "16179708111@tmomail.net"  # Verizon example
    email_address = "tbilbao@gmail.com"  # Verizon example

    msg = MIMEText("🚨 Your condition was triggered! at least 7 hit!")
    msg["Subject"] = subject_f  # Subject is usually ignored in SMS
    msg["From"] = "trader@phoenixrisen.com"
    msg["To"] = sms_address + ',' + email_address

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login("trader@phoenixrisen.com", "gtnmipopqyllwpyr")
        result = server.send_message(msg)
        # print("result::", result)
        print(f"$$--fn_receiveTriggered::sent_trader::result::{result}")
        
send_sms_email(timeName)

