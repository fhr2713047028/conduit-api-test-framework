
def test_comment_flow(article_api, auth_token):
    # 1. 创建一篇测试文章
    article_response = article_api.create_article(
        token=auth_token,
        title="评论自动化测试文章",
        description="用于测试评论功能sadsadasdasdasd",
        body="这是一篇专门用于接口自动化测试的文章",
        tag_list=["Testing"]
    )

    print("创建文章：", article_response.status_code)
    print("文章响应：", article_response.json())

    assert article_response.status_code == 200

    # 2. 提取文章 slug
    slug = article_response.json()["article"]["slug"]

    # 3. 发表评论
    comment_response = article_api.add_comment(
        token=auth_token,
        slug=slug,
        body="这是一条自动化测试评论"
    )

    print("发表评论：", comment_response.status_code)
    print("评论响应：", comment_response.json())

    # 4. 从响应中提取评论 ID
    comment_id = comment_response.json()["comment"]["id"]

    # 5. 查询评论列表
    list_response = article_api.get_comments(slug)

    print("评论列表：", list_response.status_code)
    print("评论列表内容：", list_response.json())

    # 6. 删除刚刚发表的评论
    delete_response = article_api.delete_comment(
        token=auth_token,
        slug=slug,
        comment_id=comment_id
    )

    print("删除评论：", delete_response.status_code)
