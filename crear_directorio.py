import boto3
from botocore.exceptions import ClientError

from respuestas import obtener_body, respuesta


def lambda_handler(event, context):
    try:
        body = obtener_body(event)
        nombre_bucket = body["bucket"].strip()
        directorio = body["directorio"].strip().strip("/")

        if not nombre_bucket or not directorio:
            return respuesta(
                400,
                error="Los campos 'bucket' y 'directorio' son obligatorios",
            )

        clave = f"{directorio}/"
        s3 = boto3.client("s3")
        s3.put_object(Bucket=nombre_bucket, Key=clave, Body=b"")

        return respuesta(
            201,
            mensaje="Directorio creado correctamente",
            bucket=nombre_bucket,
            directorio=clave,
        )
    except (KeyError, TypeError, ValueError):
        return respuesta(
            400,
            error="Debe enviar los campos 'bucket' y 'directorio'",
        )
    except ClientError as error:
        return respuesta(
            error.response["ResponseMetadata"]["HTTPStatusCode"],
            error=error.response["Error"]["Message"],
        )

