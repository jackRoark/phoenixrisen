from google.appengine.api import mail
from flask import Flask

app = Flask(__name__)

@app.route('/')
def send_email():
    # Define email parameters
    sender = "your-verified-email@ypid--mothers-day.appspotmail.com"  # Replace with your verified sender
    to = "roark743@gmail.com"  # Replace with the recipient's email
    subject = "Hello World from App Engine"
    body = "This is a test email sent from Google App Engine Standard Environment!"

    try:
        # Send the email using the Mail API
        mail.send_mail(sender=sender, to=to, subject=subject, body=body)
        return "Email sent successfully!"
    except Exception as e:
        return f"Failed to send email: {str(e)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)