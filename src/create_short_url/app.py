"""
Lambda: create_short_url
-------------------------
Triggered by: API Gateway  ->  POST /shorten
Input (JSON body):  { "url": "https://example.com/some/very/long/link" }
Output (JSON):      { "short_code": "aZ3kD9", "short_url": "https://<api-domain>/aZ3kD9" }

Flow:
1. Read the long URL from the request body.
2. Generate a short, random 6-character code.
3. Save the mapping (short_code -> long_url) in DynamoDB.
4. Return the short code / short URL to the caller.
"""

import json
import os
import random
import string
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])

CODE_LENGTH = 6
ALPHABET = string.ascii_letters + string.digits


def generate_short_code(length: int = CODE_LENGTH) -> str:
    return "".join(random.choice(ALPHABET) for _ in range(length))


def build_response(status_code: int, body: dict) -> dict:
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",  # allow the S3-hosted frontend to call this API
        },
        "body": json.dumps(body),
    }


def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")
        long_url = body.get("url", "").strip()

        if not long_url:
            return build_response(400, {"error": "Missing 'url' in request body"})

        if not (long_url.startswith("http://") or long_url.startswith("https://")):
            return build_response(400, {"error": "URL must start with http:// or https://"})

        # Try a few times in the rare case of a code collision
        for _ in range(5):
            short_code = generate_short_code()
            existing = table.get_item(Key={"short_code": short_code})
            if "Item" not in existing:
                break
        else:
            return build_response(500, {"error": "Could not generate a unique code, please retry"})

        table.put_item(Item={"short_code": short_code, "long_url": long_url})

        api_domain = event["requestContext"]["domainName"]
        stage = event["requestContext"].get("stage", "")
        short_url = f"https://{api_domain}/{stage}/{short_code}" if stage else f"https://{api_domain}/{short_code}"

        return build_response(200, {"short_code": short_code, "short_url": short_url})

    except Exception as exc:  # noqa: BLE001
        return build_response(500, {"error": str(exc)})
