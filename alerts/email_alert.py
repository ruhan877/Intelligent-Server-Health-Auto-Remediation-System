import smtplib
from email.mime.text import MIMEText

def send_email_alert(subject, body, email_config):
    """
    Sends an email alert.

    Args:
        subject (str)
        body (str)
        email_config (dict)
    """
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = email_config["sender"]
    msg["To"] = email_config["receiver"]

    server = smtplib.SMTP(email_config["smtp_server"], email_config["port"])
    server.starttls()
    server.login(
        email_config["sender"],
        email_config["password"]
    )
    server.send_message(msg)
    server.quit()
