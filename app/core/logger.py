import os
from datetime import datetime
from loguru import logger
import yaml

class LogManager:
    _logger_initialized = False
    _module_loggers = {}

    @classmethod
    def init_logger(cls, config_path: str = "config.yaml"):

        if cls._logger_initialized:
            return

        if not os.path.exists(config_path):
            raise FileNotFoundError(f"{config_path} not found")

        with open(config_path, "r", encoding="utf-8") as f:
            cfg = yaml.safe_load(f)

        log_cfg = cfg.get("logging", {})
        default_cfg = log_cfg.get("default", {})

        logger.remove()  # 移除默认 logger

        # 控制台输出
        if default_cfg.get("console_enable", True):
            logger.add(
                sink=lambda msg: print(msg, end=""),
                level=default_cfg.get("console_level", "DEBUG"),
                format=default_cfg.get("format"),
                backtrace=default_cfg.get("backtrace", True),
                diagnose=default_cfg.get("diagnose", True)
            )

        cls._default_cfg = default_cfg
        cls._logger_initialized = True

    @classmethod
    def get_logger(cls, module_name: str):
        if not cls._logger_initialized:
            cls.init_logger()

        # 如果模块日志已创建，直接返回绑定 logger
        if module_name in cls._module_loggers:
            return logger.bind(module=module_name)

        # 创建模块日志文件，路径 logs/<module>_<YYYY-MM-DD>.log
        logs_dir = "logs"
        os.makedirs(logs_dir, exist_ok=True)
        log_file = os.path.join(logs_dir, f"{module_name}_{datetime.now().strftime('%Y-%m-%d')}.log")

        # 添加文件输出
        sink_id = logger.add(
            log_file,
            level=cls._default_cfg.get("level", "INFO"),
            rotation=cls._default_cfg.get("rotation", "1 day"),
            retention=cls._default_cfg.get("retention", "7 days"),
            compression=cls._default_cfg.get("compression", "zip"),
            format=cls._default_cfg.get("format"),
            backtrace=cls._default_cfg.get("backtrace", True),
            diagnose=cls._default_cfg.get("diagnose", True)
        )

        cls._module_loggers[module_name] = sink_id
        return logger.bind(module=module_name)
