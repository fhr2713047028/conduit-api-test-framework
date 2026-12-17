import psycopg2


class DBClient:

    def __init__(self, db_config):
        self.connection = psycopg2.connect(
            host=db_config["host"],
            port=db_config["port"],
            user=db_config["user"],
            password=db_config["password"],
            dbname=db_config["database"]
        )

    # 查询数据
    def query(self, sql, params=None):

        cursor = self.connection.cursor()

        try:
            cursor.execute(sql, params)
            return cursor.fetchall()

        finally:
            cursor.close()

    def execute(self, sql, params=None):

        cursor = self.connection.cursor()

        try:
            cursor.execute(sql, params)

            # 返回本次 SQL 影响的行数
            return cursor.rowcount

        finally:
            cursor.close()

    # 提交事务
    def commit(self):
        self.connection.commit()

    # 回滚事务
    def rollback(self):
        self.connection.rollback()

    def delete_article_data(self, slug):

        try:
            # 1. 查询文章ID
            result = self.query(
                "SELECT id FROM article WHERE slug = %s",
                (slug,)
            )

            # 文章标题被更新后 slug 会变化（但末尾的唯一码不变），按唯一码兜底查找
            if not result:
                unique_part = slug.rsplit("-", 1)[-1]
                result = self.query(
                    "SELECT id FROM article WHERE slug LIKE %s",
                    (f"%-{unique_part}",)
                )

            # 2. 如果文章不存在，不需要删除
            if not result:
                return False

            article_id = result[0][0]

            # 3. 删除关联数据
            self.execute(
                "DELETE FROM comment WHERE article_id = %s",
                (article_id,)
            )

            self.execute(
                "DELETE FROM favorite WHERE article_id = %s",
                (article_id,)
            )

            self.execute(
                "DELETE FROM article_tag WHERE article_id = %s",
                (article_id,)
            )

            # 4. 删除文章
            deleted_count = self.execute(
                "DELETE FROM article WHERE id = %s",
                (article_id,)
            )

            # 5. 提交事务
            self.commit()

            return deleted_count == 1

        except Exception:
            # 发生异常，撤销当前事务
            self.rollback()
            raise
    # 关闭数据库连接
    def close(self):
        if self.connection:
            self.connection.close()