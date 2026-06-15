import os

import boto3
from botocore.exceptions import ClientError

from respuestas import obtener_body, respuesta


def lambda_handler(event, context):
    try:
        body = obtener_body(event)
        nombre_bucket = body["bucket"].strip()
        region = os.environ.get("AWS_REGION", "us-east-1")

        if not nombre_bucket:
            return respuesta(400, error="El nombre del bucket es obligatorio")

        s3 = boto3.client("s3", region_name=region)
        parametros = {"Bucket": nombre_bucket}

        if region != "us-east-1":
            parametros["CreateBucketConfiguration"] = {
                "LocationConstraint": region
            }

        s3.create_bucket(**parametros)

        return respuesta(
            201,
            mensaje="Bucket creado correctamente",
            bucket=nombre_bucket,
            region=region,
        )
    except (KeyError, TypeError, ValueError):
        return respuesta(400, error="Debe enviar el campo 'bucket'")
    except ClientError as error:
        return respuesta(
            error.response["ResponseMetadata"]["HTTPStatusCode"],
            error=error.response["Error"]["Message"],
        )

