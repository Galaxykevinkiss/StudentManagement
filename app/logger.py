
import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler


def setup_logging():
    # 1. 获取项目根目录
    BASE_DIR = Path(__file__).resolve().parent.parent

    # 2. 创建 logs 文件夹
    LOG_DIR = BASE_DIR / "logs"
    LOG_DIR.mkdir(exist_ok=True)

    # 3. 日志文件路径
    LOG_FILE = LOG_DIR / "app.log"



    # 7. 获取项目 Logger
    app_logger = logging.getLogger("app")
    app_logger.setLevel(logging.INFO)

    # 8. 防止重复添加处理器
    if not app_logger.handlers:
        # 4. 定义日志格式
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )

        # 5. 创建控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        # 6. 创建文件处理器
        file_handler = RotatingFileHandler(
            LOG_FILE,
            maxBytes=1024 * 1024,  # 单个日志文件达到 1MB 后触发轮转
            backupCount=3,  # 最多保留 3 个旧日志文件
            encoding="utf-8"
        )
        file_handler.setFormatter(formatter)
        app_logger.addHandler(console_handler)
        app_logger.addHandler(file_handler)


    # 9. 禁止继续向 root Logger 传递
    app_logger.propagate = False
