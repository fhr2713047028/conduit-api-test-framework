
from api.base_api import BaseApi


class ArticleApi(BaseApi):

    # 1. 创建文章
    def create_article(self, token, title, description, body, tag_list=None):

        headers = {
            "Authorization": f"Token {token}"
        }

        json_data = {
            "article": {
                "title": title,
                "description": description,
                "body": body,
                "tagList": tag_list or []
            }
        }

        return self.post(
            "/api/articles",
            headers=headers,
            json=json_data
        )

    # 2. 查询文章详情
    def get_article(self, slug):

        return self.get(f"/api/articles/{slug}")

    # 3. 更新文章
    def update_article(self, token, slug, title, description, body):

        headers = {
            "Authorization": f"Token {token}"
        }

        json_data = {
            "article": {
                "title": title,
                "description": description,
                "body": body
            }
        }

        return self.put(
            f"/api/articles/{slug}",
            headers=headers,
            json=json_data
        )

    # 4. 删除文章
    def delete_article(self, token, slug):

        headers = {
            "Authorization": f"Token {token}"
        }

        return self.delete(
            f"/api/articles/{slug}",
            headers=headers
        )

    def get_comments(self, slug):
        """查询文章评论"""
        return self.get(f"/api/articles/{slug}/comments")

    def add_comment(self, token, slug, body):
        """发表评论"""
        headers = {"Authorization": f"Token {token}"}

        json_data = {
            "comment": {
                "body": body
            }
        }

        return self.post(
            f"/api/articles/{slug}/comments",
            headers=headers,
            json=json_data
        )

    def delete_comment(self, token, slug, comment_id):
        """删除评论"""
        headers = {"Authorization": f"Token {token}"}

        return self.delete(
            f"/api/articles/{slug}/comments/{comment_id}",
            headers=headers
        )

    def favorite_article(self, token, slug):
        """收藏文章"""
        headers = {"Authorization": f"Token {token}"}

        return self.post(
            f"/api/articles/{slug}/favorite",
            headers=headers
        )

    def unfavorite_article(self, token, slug):
        """取消收藏文章"""
        headers = {"Authorization": f"Token {token}"}

        return self.delete(
            f"/api/articles/{slug}/favorite",
            headers=headers
        )
