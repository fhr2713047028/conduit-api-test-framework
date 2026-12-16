from utils.logger import logger


def test_logger():

    logger.debug("这是一条调试日志")

    logger.info("Conduit接口自动化测试开始")

    logger.warning("这是一条警告日志")

    logger.error("这是一条错误日志")

    logger.critical("这是一条严重错误日志")

    assert True