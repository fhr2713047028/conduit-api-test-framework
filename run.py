
from api.base_api import BaseApi


def main():
    # 创建 API 对象
    api = BaseApi()

    try:
        # 调用获取标签接口
        response = api.request(
            method="GET",
            path="/api/tags"
        )

        # 打印响应信息
        print("状态码：", response.status_code)
        print("响应内容：", response.json())
        print("响应时间：", response.elapsed.total_seconds())

    finally:
        # 关闭 Session
        api.close()


if __name__ == "__main__":
    main()
