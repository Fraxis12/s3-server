import json


def obtener_body(event):
    body = event.get("body", {})

    if isinstance(body, str):
        return json.loads(body)

    return body or {}


def respuesta(status_code, **datos):
    return {
        "statusCode": status_code,
        **datos,
    }

