import logging
import os


# 获取项目根目录
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# 日志文件目录
LOG_DIR = os.path.join(BASE_DIR, "logs")

# 如果目录不存在，就创建
os.makedirs(LOG_DIR, exist_ok=True)

# 日志文件路径
LOG_FILE = os.path.join(LOG_DIR, "test.log")


def get_logger():

    logger = logging.getLogger("conduit")

    # 防止重复添加处理器
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    # 日志格式
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # 输出到控制台
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # 输出到文件
    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger


logger = get_logger()