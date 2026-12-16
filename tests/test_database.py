
def test_database_connection(db_client):

    result = db_client.query(
        "SELECT current_database(), current_user"
    )

    print("数据库信息：", result)

    assert result


import time


def test_article_database_check(created_article, db_client):

    # 1. 获取Fixture提供的测试数据
    slug = created_article["slug"]
    title = created_article["title"]

    # 2. 根据slug查询数据库
    # 后端是在响应返回后才提交事务，所以这里短暂重试，避免偶发的读不到数据
    result = []
    for _ in range(20):
        result = db_client.query(
            """
            SELECT title, slug
            FROM article
            WHERE slug = %s
            """,
            (slug,)
        )
        if result:
            break
        time.sleep(0.1)

    print("数据库查询结果：", result)

    # 3. 验证文章存在
    assert result

    # 4. 验证标题和slug
    assert result[0][0] == title
    assert result[0][1] == slug

def test_database_transaction(db_client):

    # 查询当前文章数量
    before = db_client.query(
        "SELECT COUNT(*) FROM article"
    )[0][0]

    try:
        # 执行一个不会改变最终数据的更新
        db_client.execute(
            "UPDATE article SET title = title WHERE id = %s",
            (7,)
        )

        # 回滚事务
        db_client.rollback()

    except Exception:
        db_client.rollback()
        raise

    # 再次查询文章数量
    after = db_client.query(
        "SELECT COUNT(*) FROM article"
    )[0][0]

    print("事务操作前文章数量：", before)
    print("事务操作后文章数量：", after)

    assert before == after

# def test_delete_article_data(db_client):

#     # 只选择我们之前创建的测试文章
#     slug = "shu-ju-ku-jiao-cha-yan-zheng-ce-unrvdib7"

#     # 执行清理
#     result = db_client.delete_article_data(slug)

#     print("清理结果：", result)

#     # 验证文章是否已经不存在
#     article = db_client.query(
#         "SELECT id FROM article WHERE slug = %s",
#         (slug,)
#     )

#     print("清理后的查询结果：", article)

#     assert result is True
#     assert article == []