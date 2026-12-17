import uuid

import allure


@allure.feature("文章模块")
@allure.story("查询文章")
@allure.title("验证根据 slug 查询文章详情")
def test_get_article(article_api, created_article):

    slug = created_article["slug"]

    with allure.step("根据 slug 查询文章详情"):
        response = article_api.get_article(slug)

    with allure.step("验证查询结果"):
        assert response.status_code == 200

        data = response.json()["article"]

        assert data["slug"] == slug
        assert data["title"] == created_article["title"]
        assert "body" in data
        assert "tagList" in data

    print("查询结果：", response.json())


@allure.feature("文章模块")
@allure.story("查询文章")
@allure.title("验证查询不存在的文章返回 404")
def test_get_nonexistent_article(article_api):

    # 使用随机 slug，避免和库中已有文章的唯一码撞上
    slug = f"not-exist-{uuid.uuid4().hex}"

    response = article_api.get_article(slug)

    print("状态码：", response.status_code)
    print("响应内容：", response.json())

    assert response.status_code == 404
    assert response.json()["type"] == "ArticleNotFoundException"


@allure.feature("文章模块")
@allure.story("更新文章")
@allure.title("验证作者可以更新自己的文章")
def test_update_article(article_api, auth_token, created_article):

    slug = created_article["slug"]
    new_title = "修改后的标题"
    new_description = "修改后的描述"
    new_body = "这是修改后的正文。"

    with allure.step("更新文章"):
        update_response = article_api.update_article(
            token=auth_token,
            slug=slug,
            title=new_title,
            description=new_description,
            body=new_body
        )

        print("更新结果：", update_response.json())

        assert update_response.status_code == 200

        updated_article = update_response.json()["article"]

        assert updated_article["title"] == new_title
        assert updated_article["description"] == new_description
        assert updated_article["body"] == new_body

    with allure.step("使用新 slug 查询并验证更新结果"):
        # 修改标题后后端会生成新的 slug
        new_slug = updated_article["slug"]
        assert new_slug != slug

        response = article_api.get_article(new_slug)

        assert response.status_code == 200

        data = response.json()["article"]

        assert data["slug"] == new_slug
        assert data["title"] == new_title
        assert data["description"] == new_description
        assert data["body"] == new_body
