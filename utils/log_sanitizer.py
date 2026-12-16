def sanitize_data(data):
    """
    对敏感字段进行脱敏
    """

    sensitive_keys = [
        "password",
        "token",
        "authorization",
        "access_token",
        "refresh_token"
    ]

    if isinstance(data, dict):

        result = {}

        for key, value in data.items():

            if key.lower() in sensitive_keys:
                result[key] = "******"

            else:
                result[key] = sanitize_data(value)

        return result

    elif isinstance(data, list):

        return [
            sanitize_data(item)
            for item in data
        ]

    else:
        return data

    
def sanitize_headers(headers):
    """
    对请求头中的敏感信息进行脱敏
    """

    if not headers:
        return {}

    result = {}

    sensitive_headers = [
        "authorization",
        "cookie",
        "set-cookie",
        "x-api-key"
    ]

    for key, value in headers.items():

        if key.lower() in sensitive_headers:
            result[key] = "******"

        else:
            result[key] = value

    return result
