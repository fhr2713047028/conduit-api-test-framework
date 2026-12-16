from api.base_api import BaseApi


class UserApi(BaseApi):

    def register(self, username, email, password):
        """
        用户注册接口
        """
        data = {
            "user": {
                "username": username,
                "email": email,
                "password": password
            }
        }

        return self.post(
            "/api/users",
            json=data
        )

    def login(self, email, password):
        """
        用户登录接口
        """
        data = {
            "user": {
                "email": email,
                "password": password
            }
        }

        return self.post(
            "/api/users/login",
            json=data
        )

    def get_current_user(self, token):
        """
        获取当前登录用户信息
        """

        headers = {
        "Authorization": f"Token {token}"
        }

        return self.get(
            "/api/user",
            headers=headers
        )

    def get_profile(self, username, token=None):

        headers = {}

        if token:
            headers["Authorization"] = f"Token {token}"

        return self.get(
            f"/api/profiles/{username}",
            headers=headers
        )


    def follow_user(self, token, username):
        """关注用户"""
        headers = {
            "Authorization": f"Token {token}"
        }

        return self.post(
            f"/api/profiles/{username}/follow",
            headers=headers
        )


    def unfollow_user(self, token, username):
        """取消关注用户"""
        headers = {
            "Authorization": f"Token {token}"
        }

        return self.delete(
            f"/api/profiles/{username}/follow",
            headers=headers
        )