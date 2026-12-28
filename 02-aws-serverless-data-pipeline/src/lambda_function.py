import json
import boto3
from processor import process_csv

s3 = boto3.client("s3")


def lambda_handler(event, context):
    try:
        record = event["Records"][0]

        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]

        response = s3.get_object(
            Bucket=bucket,
            Key=key
        )

        csv_content = response["Body"].read().decode("utf-8")

        results = process_csv(csv_content)

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Data processed successfully",
                "results": results
            })
        }

    except Exception as error:
        print(f"Processing failed: {error}")
        raise
