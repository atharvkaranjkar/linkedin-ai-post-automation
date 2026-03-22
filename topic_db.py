import csv
import os

import boto3
from botocore.exceptions import ClientError

FILE = "topics.csv"


def _get_backend():
    return os.getenv("TOPIC_STORE_BACKEND", "csv").strip().lower()


def _get_table_name():
    return os.getenv("TOPIC_TABLE_NAME", "linkedin-post-topics").strip()


def _get_dynamodb_table():
    resource = boto3.resource(
        "dynamodb",
        region_name=os.getenv("AWS_REGION", "us-east-1")
    )
    return resource.Table(_get_table_name())


def _topic_exists_csv(topic):
    try:
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if topic in row:
                    return True
    except FileNotFoundError:
        return False

    return False


def _save_topic_csv(topic):
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([topic])

    print("Saved topic locally:", topic)


def _topic_exists_dynamodb(topic):
    table = _get_dynamodb_table()
    response = table.get_item(Key={"topic": topic})
    return "Item" in response


def _save_topic_dynamodb(topic):
    table = _get_dynamodb_table()

    try:
        table.put_item(
            Item={"topic": topic},
            ConditionExpression="attribute_not_exists(topic)"
        )
        print("Saved topic in DynamoDB:", topic)
    except ClientError as exc:
        if exc.response["Error"]["Code"] == "ConditionalCheckFailedException":
            print("Topic already exists in DynamoDB:", topic)
            return
        raise


def topic_exists(topic):
    if _get_backend() == "dynamodb":
        return _topic_exists_dynamodb(topic)
    return _topic_exists_csv(topic)


def save_topic(topic):
    if _get_backend() == "dynamodb":
        _save_topic_dynamodb(topic)
        return
    _save_topic_csv(topic)
