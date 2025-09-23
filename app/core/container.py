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

    # 注册config
    config = providers.Singleton(AppSettings)

    # 注册日志
    logger = providers.Singleton()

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






