import pytest
from api.user_api import UserApi
from jsonschema import validate
from schemas.user_schema import LOGIN_SCHEMA
from jsonschema.exceptions import ValidationError
from utils.schema_validator import validate_schema
import allure


def test_register(user_api):

    response = user_api.register(
        username="test_user_003",
        email="test003@example.com",
        password="12345678"
    )

    print("状态码：", response.status_code)
    print("响应内容：", response.json())

    # 检查响应中是否存在 user
    data = response.json()

    assert "user" in data

    # 检查注册邮箱
    assert data["user"]["email"] == "test003@example.com"


@allure.feature("用户模块")
@allure.story("用户登录")
@allure.title("验证用户使用正确账号密码登录")
def test_login(user_api):

    with allure.step("发送登录请求"):

        response = user_api.login(
            email="test001@example.com",
            password="12345678"
        )

    with allure.step("验证HTTP状态码"):

        assert response.status_code == 200

    with allure.step("验证响应数据结构"):

        response_data = response.json()

        validate_schema(response_data, LOGIN_SCHEMA)

    print("登录接口JSON Schema校验通过！")
    print("用户名：", response_data["user"]["username"])
@pytest.mark.parametrize(
    "email,password,expected_status",
    [
        ("test001@example.com", "12345678", 200),
        ("test001@example.com", "wrongpassword", 400),
    ]
)
def test_login_params(user_api, email, password, expected_status):

    response = user_api.login(
        email=email,
        password=password
    )

    assert response.status_code == expected_status

def test_get_current_user(user_api, auth_token):

    response = user_api.get_current_user(auth_token)

    print("状态码：", response.status_code)
    print("用户信息：", response.json())

    assert response.status_code == 200


def test_follow_user(user_api, auth_token):

    # 1. 指定要关注的目标用户
    target_username = "test_user_002"

    # 2. 关注用户 B
    follow_response = user_api.follow_user(
        token=auth_token,
        username=target_username
    )

    print("关注状态码：", follow_response.status_code)
    print("关注响应：", follow_response.json())

    assert follow_response.status_code == 200

    # 3. 查询用户 B 的资料
    profile_response = user_api.get_profile(
    username=target_username,
    token=auth_token
)

    print("用户资料：", profile_response.json())

    assert profile_response.status_code == 200

    profile = profile_response.json()["profile"]

    # 4. 验证当前用户已经关注用户 B
    assert profile["following"] is True

    # 5. 取消关注用户 B
    unfollow_response = user_api.unfollow_user(
        token=auth_token,
        username=target_username
    )

    print("取消关注状态码：", unfollow_response.status_code)

    # 6. 再次查询用户资料
    final_response = user_api.get_profile(target_username)

    assert final_response.status_code == 200

    final_profile = final_response.json()["profile"]

    # 7. 验证已经取消关注
    assert final_profile["following"] is False
def test_login_schema_invalid():

    response_data = {
        "user": {
            "email": "abc",
            "username": "test_user",
            "bio": "",
            "image": "not-a-url",
            "token": "test_token"
        }
    }

    try:
        validate_schema(response_data, LOGIN_SCHEMA)

    except AssertionError as e:
        print("成功发现响应数据异常：", e)

    else:
        assert False, "Schema没有发现异常"