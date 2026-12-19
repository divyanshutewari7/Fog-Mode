
import os
import boto3

ses = boto3.client(
    "ses",
    region_name=os.getenv("AWS_REGION", "ap-south-1")
)

SENDER_EMAIL = os.getenv("SES_SENDER_EMAIL", "")


def send_notification(email, subject, message):
    if not SENDER_EMAIL:
        raise RuntimeError("SES_SENDER_EMAIL is not configured.")

    if not email:
        raise ValueError("Recipient email is required.")

    response = ses.send_email(
        Source=SENDER_EMAIL,
        Destination={
            "ToAddresses": [email]
        },
        Message={
            "Subject": {
                "Data": subject[:100],
                "Charset": "UTF-8"
            },
            "Body": {
                "Text": {
                    "Data": message,
                    "Charset": "UTF-8"
                }
            }
        }
    )

    return {
        "success": True,
        "message_id": response["MessageId"],
        "recipient": email,
        "delivery_mode": "INDIVIDUAL"
    }
