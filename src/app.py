import json
import boto3
from common.utils import respondSuccess, respondError

BUCKET_NAME = "exception-log-bucket"

def lambda_handler(event, context):
    try:
        body = event.get('headers')
        if body is None:
            raise ValueError("Request body is required")

        return save_notification(body)
    except ValueError as ex:
        return respondError(400, str(ex))
    except Exception as ex:
        return respondError(500, str(ex))


def save_notification(json_notification):
    exception_data = json.loads(json_notification)

    s3 = boto3.resource('s3')
    s3.Bucket(BUCKET_NAME).put_object(
        Body=json_notification,
        Key=exception_data.get('key'),
    )
    return respondSuccess({})

