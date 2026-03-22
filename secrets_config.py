import json
import os

import boto3

_cached_secret = None


def _get_region():
    return os.getenv("AWS_REGION") or os.getenv("AWS_DEFAULT_REGION") or "us-east-1"


def _get_secret_payload():
    global _cached_secret

    if _cached_secret is not None:
        return _cached_secret

    secret_name = os.getenv("APP_SECRET_NAME")
    if not secret_name:
        _cached_secret = {}
        return _cached_secret

    client = boto3.client("secretsmanager", region_name=_get_region())
    response = client.get_secret_value(SecretId=secret_name)
    secret_string = response.get("SecretString", "{}")
    _cached_secret = json.loads(secret_string)
    return _cached_secret


def get_config_value(name):
    value = os.getenv(name)
    if value:
        return value

    secret_payload = _get_secret_payload()
    return secret_payload.get(name)
