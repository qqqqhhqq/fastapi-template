import os
from datetime import datetime

from app.core.config import AppSettings
from loguru import logger

class LogManager:
    _logger_initialized = False
    _module_loggers = {}
    _default_cfg: dict = {}

    @classmethod
    def init_logger(cls, config: AppSettings):
        """初始化日志系统"""

        if cls._logger_initialized:
            return

        log_cfg = config.logging

        logger.remove()  # 移除默认 logger

        # 控制台输出
        if log_cfg.console_enable:
            logger.add(
                sink=lambda msg: print(msg, end=""),
                level=log_cfg.console_level,
                format=log_cfg.format,
                backtrace=log_cfg.backtrace,
                diagnose=log_cfg.diagnose,
            )

        cls._default_cfg = log_cfg.model_dump()  # 存储字典，方便后续使用
        cls._logger_initialized = True

    @classmethod
    def get_logger(cls, module_name: str):
        """获取指定模块的 logger"""
        if not cls._logger_initialized:
            raise RuntimeError("Logger not initialized, call LogManager.init_logger(config) first")

        # 如果模块日志已创建，直接返回绑定 logger
        if module_name in cls._module_loggers:
            return logger.bind(module=module_name)

        # 创建模块日志文件，路径 logs/<module>_<YYYY-MM-DD>.log
        logs_dir = "logs"
        os.makedirs(logs_dir, exist_ok=True)
        log_file = os.path.join(
            logs_dir,
            f"{module_name}_{datetime.now().strftime('%Y-%m-%d')}.log",
        )

        # 添加文件输出
        sink_id = logger.add(
            log_file,
            level=cls._default_cfg.get("level", "INFO"),
            rotation=cls._default_cfg.get("rotation", "1 day"),
            retention=cls._default_cfg.get("retention", "7 days"),
            compression=cls._default_cfg.get("compression", "zip"),
            format=cls._default_cfg.get("format"),
            backtrace=cls._default_cfg.get("backtrace", True),
            diagnose=cls._default_cfg.get("diagnose", True),
        )

        cls._module_loggers[module_name] = sink_id
        return logger.bind(module=module_name)
