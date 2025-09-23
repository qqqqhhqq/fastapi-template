from dependency_injector import containers, providers

from app.core.config import AppSettings
from app.core.logger import LogManager
from app.db.database import Database
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService


class Container(containers.DeclarativeContainer):
    '''
     DI容器 ，管理所有的依赖
    '''
    # wire注入
    wiring_config = containers.WiringConfiguration(
        packages=["services" , "app.api.v1" ],  # 自动注入 services 里的依赖
    )

    # 注册config
    config = providers.Singleton(AppSettings)

    # 注册日志
    # 日志初始化（保证应用启动时就执行）
    log_manager = providers.Resource(
        lambda settings: LogManager.init_logger(settings),
        settings=config,
    )

    # logger 工厂方法
    logger_factory = providers.Factory(
        lambda module_name: LogManager.get_logger(module_name)
    )

    # 注册数据库
    db = providers.Singleton(Database, config=config)
    session_provider = providers.Factory(lambda db: db.session_provider(), db)

    # 注册用户服务
    user_repository = providers.Factory(
        UserRepository,
        session=session_provider
    )
    user_service = providers.Factory(
        UserService,
        repo=user_repository,
    )






