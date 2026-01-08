import requests

def send_slack_alert(message, webhook_url):
    """
    Sends alert to Slack channel.
    """
    payload = {
        "text": message
    }

    requests.post(webhook_url, json=payload)
