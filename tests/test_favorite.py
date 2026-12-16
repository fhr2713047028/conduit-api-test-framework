
def test_favorite_flow(article_api, auth_token):

    article_response = article_api.create_article(
        token=auth_token,
        title="收藏自动化测试文章",
        description="这是一篇用于测试收藏功能的文章描述",
        body="测试收藏和取消收藏sdasd",
        tag_list=["Testing"]
    )

    print("\n========== 创建文章接口调试 ==========")
    print("状态码：", article_response.status_code)
    print("响应 JSON：", article_response.json())
    print("请求 URL：", article_response.request.url)
    print("请求 Body：", article_response.request.body)
    print("======================================")

    assert article_response.status_code == 200

    slug = article_response.json()["article"]["slug"]

    # 2. 收藏文章
    favorite_response = article_api.favorite_article(
        token=auth_token,
        slug=slug
    )

    print("收藏状态码：", favorite_response.status_code)
    print("收藏响应：", favorite_response.json())

    # 3. 查询文章详情
    detail_response = article_api.get_article(slug)

    print("收藏后的文章详情：", detail_response.json())

    # # 4. 取消收藏
    # unfavorite_response = article_api.unfavorite_article(
    #     token=auth_token,
    #     slug=slug
    # )

    # print("取消收藏状态码：", unfavorite_response.status_code)
    # print("取消收藏响应：", unfavorite_response.json())

    # # 5. 再次查询文章详情
    # final_response = article_api.get_article(slug)

    # print("取消收藏后的文章详情：", final_response.json())
