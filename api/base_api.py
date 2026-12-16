
import requests
import time

from config.settings import BASE_URL, TIMEOUT, HEADERS
from utils.logger import logger
from utils.log_sanitizer import sanitize_data, sanitize_headers


class BaseApi:

    def __init__(self):
        # 创建 Session 会话
        self.session = requests.Session()

        # 设置默认请求头
        self.session.headers.update(HEADERS)

        # 保存请求和响应记录，供失败用例生成 Allure 附件
        self.request_records = []

    def request(self, method, path, **kwargs):
        """
        统一 HTTP 请求方法
        """

        url = BASE_URL + path
        start_time = time.time()

        logger.info(f"发送请求：{method} {url}")

        # 获取请求头
        request_headers = self.session.headers.copy()
        request_headers.update(kwargs.get("headers") or {})

        # 请求头脱敏
        safe_headers = sanitize_headers(request_headers)
        logger.info(f"请求头：{safe_headers}")

        # 获取请求参数
        request_data = kwargs.get("json")
        if request_data is None:
            request_data = kwargs.get("data")

        # 请求参数脱敏
        safe_data = sanitize_data(request_data)

        if safe_data:
            logger.info(f"请求参数：{safe_data}")

        # 保存本次请求信息
        request_info = {
            "method": method,
            "url": url,
            "headers": safe_headers,
            "params": sanitize_data(kwargs.get("params")),
            "request_body": safe_data,
            "response_status": None,
            "response_headers": None,
            "response_body": None,
            "elapsed_time": None,
            "error": None
        }

        try:
            response = self.session.request(
                method=method,
                url=url,
                timeout=TIMEOUT,
                **kwargs
            )

            elapsed_time = time.time() - start_time

            # 获取响应内容
            try:
                response_body = response.json()
            except ValueError:
                response_body = response.text

            # 保存响应信息
            request_info.update({
                "response_status": response.status_code,
                "response_headers": sanitize_headers(response.headers),
                "response_body": sanitize_data(response_body),
                "elapsed_time": round(elapsed_time, 3)
            })

            logger.info(
                f"请求完成：{method} {url} | "
                f"状态码：{response.status_code} | "
                f"响应时间：{elapsed_time:.3f}s"
            )

            return response

        except requests.RequestException as e:

            request_info["error"] = str(e)

            logger.error(
                f"请求异常：{method} {url} | 错误信息：{e}"
            )

            raise

        finally:
            # 无论请求成功还是失败，都保存请求记录
            self.request_records.append(request_info)

    def close(self):
        # 关闭 Session
        self.session.close()

    def get(self, path, **kwargs):
        return self.request("GET", path, **kwargs)

    def post(self, path, **kwargs):
        return self.request("POST", path, **kwargs)

    def put(self, path, **kwargs):
        return self.request("PUT", path, **kwargs)

    def delete(self, path, **kwargs):
        return self.request("DELETE", path, **kwargs)
