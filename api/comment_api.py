
from api.base_api import BaseApi


class CommentApi(BaseApi):

    def get_comments(self, slug):
        """
        查询文章评论
        """
        return self.get(
            f"/api/articles/{slug}/comments"
        )

    def add_comment(self, token, slug, body):
        """
        发表评论
        """
        headers = {
            "Authorization": f"Token {token}"
        }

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
        """
        删除评论
        """
        headers = {
            "Authorization": f"Token {token}"
        }

        return self.delete(
            f"/api/articles/{slug}/comments/{comment_id}",
            headers=headers
        )
