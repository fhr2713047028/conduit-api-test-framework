
import pytest
import json
import os
import allure

from api.user_api import UserApi
from api.article_api import ArticleApi
from api.comment_api import CommentApi

from database.db_client import DBClient
from config.settings import DB_CONFIG
from utils.logger import LOG_FILE


# ==================================================
# 一、Pytest Hook：监听测试执行结果
# ==================================================

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    监听测试用例执行结果。

    当测试失败时：
    1. 获取当前测试使用的 API 对象
    2. 获取请求和响应记录
    3. 自动附加请求信息到 Allure
    4. 自动附加失败原因
    5. 自动附加项目日志
    """

    outcome = yield
    report = outcome.get_result()

    # 只处理失败的 setup 和 call 阶段
    if report.failed and report.when in ("setup", "call"):

        # ==========================================
        # 1. 附加请求和响应信息
        # ==========================================

        for fixture_name, fixture_value in item.funcargs.items():

            # 判断 Fixture 对象是否存在请求记录
            if hasattr(fixture_value, "request_records"):

                records = fixture_value.request_records

                if records:

                    request_json = json.dumps(
                        records,
                        ensure_ascii=False,
                        indent=4,
                        default=str
                    )

                    allure.attach(
                        request_json,
                        name=f"{fixture_name}_请求与响应信息",
                        attachment_type=allure.attachment_type.JSON
                    )

        # ==========================================
        # 2. 附加测试失败信息
        # ==========================================

        allure.attach(
            f"测试用例：{item.nodeid}\n"
            f"失败阶段：{report.when}\n"
            f"失败信息：{report.longrepr}",
            name="测试失败信息",
            attachment_type=allure.attachment_type.TEXT
        )

        # ==========================================
        # 3. 附加项目执行日志
        # ==========================================

        if os.path.exists(LOG_FILE):

            with open(LOG_FILE, "r", encoding="utf-8") as f:
                log_content = f.read()

            if log_content.strip():

                allure.attach(
                    log_content,
                    name="项目执行日志",
                    attachment_type=allure.attachment_type.TEXT
                )


# ==================================================
# 二、User API Fixture
# ==================================================

@pytest.fixture
def user_api():

    # 1. 创建 UserApi 对象
    api = UserApi()

    # 2. 将对象提供给测试用例
    yield api

    # 3. 测试结束后关闭 Session
    api.close()


# ==================================================
# 三、登录 Token Fixture
# ==================================================

@pytest.fixture
def auth_token(user_api):

    # 1. 调用登录接口
    response = user_api.login(
        email="test001@example.com",
        password="12345678"
    )

    # 2. 判断登录是否成功
    assert response.status_code == 200

    # 3. 获取响应 JSON
    data = response.json()

    # 4. 提取 Token
    token = data["user"]["token"]

    # 5. 返回 Token
    return token


# ==================================================
# 四、Article API Fixture
# ==================================================

@pytest.fixture
def article_api():

    api = ArticleApi()

    yield api

    api.close()


# ==================================================
# 五、Comment API Fixture
# ==================================================

@pytest.fixture
def comment_api():

    api = CommentApi()

    yield api

    api.close()


# ==================================================
# 六、数据库 Fixture
# ==================================================

@pytest.fixture
def db_client():

    db = DBClient(DB_CONFIG)

    yield db

    db.close()


# ==================================================
# 七、创建文章 Fixture
# ==================================================

@pytest.fixture
def created_article(article_api, auth_token, db_client):

    slug = None

    try:

        # 1. 创建测试文章
        response = article_api.create_article(
            token=auth_token,
            title="Fixture自动清理测试文章",
            description="测试异常清理机制dsadsadasdsadasdsad",
            body="用于测试Fixture异常清理",
            tag_list=["Python"]
        )
        print("文章创建状态码：", response.status_code)
        print("文章创建响应内容：", response.text)
        
        # 2. 判断创建是否成功
        assert response.status_code == 200

        # 3. 获取文章 slug
        article_data = response.json()["article"]
        slug = article_data["slug"]

        print("创建测试文章：", slug)

        # 4. 将数据交给测试函数
        yield {
            "slug": slug,
            "title": article_data["title"]
        }

    finally:

        # 5. 测试结束后自动清理
        if slug:

            result = db_client.delete_article_data(slug)

            print("自动清理结果：", result)
