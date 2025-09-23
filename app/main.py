import uvicorn
import yaml
import argparse

from fastapi import FastAPI

from app.api import health
from app.api.v1.api import v1_router
from app.api.v1.endpoints import user
from app.core.config import AppSettings
from app.core.container import Container
from app.middlewares.logger_middleware import RequestLoggerMiddleware
from app.models import models

def setup_routes(app: FastAPI, container: Container):
    """注册路由"""
    app.include_router(health.router)
    app.include_router(v1_router)

def register_middleware(app: FastAPI):
    """注册中间件"""

def create_app(config_json : dict ) -> FastAPI:
    settings = AppSettings(**config_json)
    container = Container()
    container.init_resources()
    logger = container.logger_factory("app")
    logger.info(f"app config: {config_json}")
    container.config.override(settings)
    db = container.db()
    db.create_tables(models)
    app = FastAPI()
    app.container = container


    #注册路由
    setup_routes(app, container)
    register_middleware(app)

    return app

def main(args):
    # 加载配置
    with open(args.config_file, 'r', encoding='utf-8') as f:
        config_json :  dict = yaml.load(f, Loader=yaml.FullLoader)

    app = create_app(config_json)
    uvicorn.run(app, host=args.host, port=args.port)

if __name__ == '__main__':
    # 加载命令行参数
    parser = argparse.ArgumentParser(description='FastAPI启动参数')
    parser.add_argument('--env', default='dev')
    parser.add_argument('--config_file', default='../config/config.yaml')
    parser.add_argument("--host", default='0.0.0.0')
    parser.add_argument("--port", default=8081, type=int)

    args = parser.parse_args()

    main(args)