from utils.log_sanitizer import sanitize_data


def test_sanitize_data():

    data = {
        "email": "test001@example.com",
        "password": "12345678",
        "token": "abcdef123456",
        "user": {
            "username": "test_user",
            "access_token": "test_access_token"
        }
    }

    result = sanitize_data(data)

    print("脱敏结果：", result)

    assert result["password"] == "******"
    assert result["token"] == "******"
    assert result["user"]["access_token"] == "******"
    assert result["email"] == "test001@example.com"

from utils.log_sanitizer import sanitize_headers


def test_sanitize_headers():

    headers = {
        "Content-Type": "application/json",
        "Authorization": "Token abc123456",
        "Cookie": "sessionid=123456",
        "X-API-Key": "secret_key"
    }

    result = sanitize_headers(headers)

    print("请求头脱敏结果：", result)

    assert result["Authorization"] == "******"
    assert result["Cookie"] == "******"
    assert result["X-API-Key"] == "******"
    assert result["Content-Type"] == "application/json"