from contextlib import contextmanager
from typing import Generator

from sqlmodel import SQLModel, create_engine, Session

from app.core.config import AppSettings, DatabaseSettings



class Database:

    def __init__(self, config: AppSettings):

        db_setting: DatabaseSettings = config.database
        self.db_type = db_setting.type
        self.host = db_setting.host
        self.port = db_setting.port
        self.username = db_setting.username
        self.password = db_setting.password
        self.db = db_setting.db
        self.echo = True

        if self.db_type == "postgresql":
            self.driver = "postgresql+psycopg2"

        elif self.db_type == "mysql":
            self.driver = "mysql+pymysql"
        else:
            raise ValueError(f"Unsupported database type: {self.db_type}")

        self.database_url = f"{self.driver}://{self.username}:{self.password}@{self.host}:{self.port}/{self.db}"
        self.engine = create_engine(self.database_url, echo=self.echo, future=True)

    def create_tables(self, *models):
        """根据传入模型创建表"""
        SQLModel.metadata.create_all(self.engine)

    @contextmanager
    def session(self) -> Generator[Session, None, None]:
        """上下文管理的 session，用于手动调用"""
        with Session(self.engine) as session:
            try:
                yield session
                session.commit()
            except:
                session.rollback()
                raise

    def get_session(self) -> Generator[Session, None, None]:
        """FastAPI 依赖注入版本，每次请求创建一个 session"""
        with Session(self.engine) as session:
            try:
                yield session
                session.commit()
            except:
                session.rollback()
                raise
            finally:
                session.close()

    def session_provider(self) -> Session:
        """供容器使用，直接返回一个新的 Session 实例"""
        return Session(self.engine)



