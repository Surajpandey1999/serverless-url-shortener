"""
Lambda: redirect
-----------------
Triggered by: API Gateway  ->  GET /{shortCode}
Looks up the short_code in DynamoDB and returns an HTTP 301 redirect
to the original long URL. If not found, returns a 404 JSON error.
"""

import json
import os
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])


def lambda_handler(event, context):
    short_code = event.get("pathParameters", {}).get("shortCode")

    if not short_code:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "Missing short code in path"}),
        }

    result = table.get_item(Key={"short_code": short_code})
    item = result.get("Item")

    if not item:
        return {
            "statusCode": 404,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": "Short URL not found"}),
        }

    return {
        "statusCode": 301,
        "headers": {
            "Location": item["long_url"],
        },
    }
