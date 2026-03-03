from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return response

    data = response.data
    message = "Request failed"

    if isinstance(data, dict):
        detail = data.get("detail")
        if isinstance(detail, list):
            message = " ".join(str(item) for item in detail)
        elif detail is not None:
            message = str(detail)
        elif response.status_code == 400:
            message = "Validation error"
    else:
        message = str(data)

    payload = {
        "status": response.status_code,
        "message": message,
    }
    if response.status_code == 400:
        payload["errors"] = data

    response.data = payload
    return response
