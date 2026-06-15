import base64
import binascii

import boto3
from botocore.exceptions import ClientError

from respuestas import obtener_body, respuesta


def lambda_handler(event, context):
    try:
        body = obtener_body(event)
        nombre_bucket = body["bucket"].strip()
        directorio = body["directorio"].strip().strip("/")
        nombre_archivo = body["nombre_archivo"].strip().split("/")[-1]
        contenido = base64.b64decode(
            body["contenido_base64"],
            validate=True,
        )

        if not nombre_bucket or not directorio or not nombre_archivo:
            return respuesta(400, error="Todos los campos son obligatorios")

        clave = f"{directorio}/{nombre_archivo}"
        s3 = boto3.client("s3")
        s3.put_object(
            Bucket=nombre_bucket,
            Key=clave,
            Body=contenido,
            ContentType=body.get(
                "tipo_contenido",
                "application/octet-stream",
            ),
        )

        return respuesta(
            201,
            mensaje="Archivo subido correctamente",
            bucket=nombre_bucket,
            archivo=clave,
            bytes=len(contenido),
        )
    except (KeyError, TypeError, ValueError, binascii.Error):
        return respuesta(
            400,
            error=(
                "Envíe 'bucket', 'directorio', 'nombre_archivo' y "
                "'contenido_base64' válido"
            ),
        )
    except ClientError as error:
        return respuesta(
            error.response["ResponseMetadata"]["HTTPStatusCode"],
            error=error.response["Error"]["Message"],
        )

