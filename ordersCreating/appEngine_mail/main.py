from flask import Flask
from google.appengine.api import mail

app = Flask(__name__)

@app.route('/')
def hello():
    # Send Mail
    message = mail.EmailMessage(
        sender="pid--mothers-day@appspot.gserviceaccount.com",  # Replace with your email
        subject="Hello, World! Email from App Engine")

    message.to = "tbilbao@gmail.com"  # Replace with recipient
    message.body = """Dear Recipient,

Hello, World!\n\nThis email was sent using the App Engine Mail API.\n"""

    message.send()

    return "Hello, World! Email sent."

# Add more routes and logic here
