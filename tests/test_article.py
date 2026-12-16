
# def test_create_article(article_api, auth_token):

#     response = article_api.create_article(
#         token=auth_token,
#         title="自动化测试学习记录",
#         description="Conduit接口自动化测试项目实战",
#         body="今天学习Python接口自动化测试。",
#         tag_list=["Python", "Testing"]
#     )

#     print("状态码：", response.status_code)
#     print("响应内容：", response.json())

#     assert response.status_code == 200

#     data = response.json()

#     slug = data["article"]["slug"]

#     print("文章的 slug:", slug)

#     assert "article" in data
#     assert data["article"]["title"] == "自动化测试学习记录"
#     assert data["article"]["slug"]


def test_get_article(article_api, auth_token):


    slug = "zi-dong-hua-ce-shi-xue-xi-ji-lu-0jhumsfs"

    # 3. 根据 slug 查询文章
    response = article_api.get_article(slug)

    print("查询结果：", response.json())

    # 4. 验证查询结果
    assert response.status_code == 200

    data = response.json()

    assert data["article"]["slug"] == slug
    assert data["article"]["title"] == "自动化测试学习记录"
    assert data["article"]["body"] == "今天学习Python接口自动化幸存者试。"


def test_update_article(article_api, auth_token):



    slug = "zi-dong-hua-ce-shi-xue-xi-ji-lu-0jhumsfs"

    # 3. 修改文章
    update_response = article_api.update_article(
        token=auth_token,
        slug=slug,
        title="修改后的标题",
        description="修改后的描述",
        body="这是修改后的正文。"
    )

    print("更新结果：", update_response.json())

    # 4. 验证更新成功
    assert update_response.status_code == 200

    # 5. 再次查询文章
    response = article_api.get_article(slug)

    assert response.status_code == 200

    data = response.json()["article"]

    # 6. 验证更新后的内容
    assert data["title"] == "修改后的标题"
    assert data["description"] == "修改后的描述"
    assert data["body"] == "这是修改后的正文。"


# def test_delete_article(article_api, auth_token):



#     # 2. 获取 slug
#     slug = ""

#     # 3. 删除文章
#     delete_response = article_api.delete_article(
#         token=auth_token,
#         slug=slug
#     )

#     print("删除状态码：", delete_response.status_code)

#     # 4. 验证删除接口返回
#     assert delete_response.status_code == 200

#     # 5. 再次查询已经删除的文章
#     get_response = article_api.get_article(slug)

#     print("删除后查询状态码：", get_response.status_code)
#     print("删除后查询内容：", get_response.text)

#     # 6. 验证文章不存在
#     assert get_response.status_code == 404
