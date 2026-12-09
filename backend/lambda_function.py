import json
import os
import boto3
from decimal import Decimal

dynamodb = boto3.resource("dynamodb")
table_name = os.environ.get("TABLE_NAME", "cloud-resume-visitors")
table = dynamodb.Table(table_name)


def lambda_handler(event, context):
    response = table.update_item(
        Key={"id": "1"},
        UpdateExpression="ADD #views :inc",
        ExpressionAttributeNames={"#views": "views"},
        ExpressionAttributeValues={":inc": Decimal(1)},
        ReturnValues="UPDATED_NEW",
    )

    views = int(response["Attributes"]["views"])

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
        },
        "body": json.dumps({"views": views}),
    }
