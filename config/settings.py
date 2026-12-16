
import yaml
import os

# 获取当前文件所在目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 拼接配置文件路径
CONFIG_PATH = os.path.join(BASE_DIR, "config.yaml")

# 读取 YAML 文件
with open(CONFIG_PATH, "r", encoding="utf-8") as file:
    config = yaml.safe_load(file)

# 获取当前环境
ENV = os.getenv("TEST_ENV", config["env"])

# 获取当前环境对应的配置
ENV_CONFIG = config["environments"][ENV]

# 获取服务地址
# 如果设置了 BASE_URL 环境变量，优先使用环境变量
BASE_URL = os.getenv(
    "BASE_URL",
    ENV_CONFIG["base_url"]
)

# 获取超时时间
TIMEOUT = ENV_CONFIG["timeout"]

# 默认请求头
HEADERS = {
    "Content-Type": "application/json"
}

# 数据库配置
DB_CONFIG = config["database"].copy()

# 如果设置了 DB_HOST 环境变量，优先使用环境变量
DB_CONFIG["host"] = os.getenv(
    "DB_HOST",
    DB_CONFIG["host"]
)
DB_CONFIG["password"] = os.getenv(
    "DB_PASSWORD",
    DB_CONFIG.get("password", "")
)