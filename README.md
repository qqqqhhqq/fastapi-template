


# FastAPI 项目模板

基于 FastAPI 的现代 Web API 项目模板，采用依赖注入架构，支持 PostgreSQL 和 Redis。

## 🚀 特性

- **FastAPI**: 高性能的现代 Python Web 框架
- **SQLModel**: 基于 Pydantic 和 SQLAlchemy 的 ORM
- **依赖注入**: 使用 dependency-injector 实现松耦合架构
- **数据库支持**: PostgreSQL + Redis
- **配置管理**: 基于 Pydantic Settings 的配置系统
- **日志系统**: 集成 Loguru 日志库
- **容器化**: Docker Compose 一键部署

## 📁 项目结构

```bash
fastapi-template/
├── app/                           # 应用包（生产代码）
│   ├── main.py                    # FastAPI 实例 & 注册路由（入口）
│   ├── core/
│   │   ├── config.py              # 配置（Pydantic BaseSettings）
│   │   ├── container.py           # 依赖注入容器
│   │   └── logger.py              # 日志配置
│   ├── api/
│   │   ├── health.py              # 健康检查接口
│   │   └── v1/
│   │       ├── api.py             # 路由汇总
│   │       └── endpoints/
│   │           └── user.py        # 用户相关接口
│   ├── models/                    # 数据库模型（SQLModel）
│   │   ├── __init__.py
│   │   ├── models.py
│   │   └── user.py
│   ├── schemas/                   # Pydantic 模型（请求/响应 DTO）
│   │   └── user.py
│   ├── services/                  # 业务逻辑服务
│   │   └── user_service.py
│   ├── dao/                       # 数据访问层
│   │   └── user_dao.py
│   ├── middlewares/               # 中间件
│   │   └── logger_middleware.py
│   └── utils/                     # 公共工具函数
│
├── config/                        # 配置文件
│   └── config.yaml               # 应用配置
├── data/                         # 数据存储目录
│   ├── pgsql/                    # PostgreSQL 数据
│   └── redis/                    # Redis 数据
├── docker-compose.yaml           # Docker 编排文件
├── requirements.txt              # Python 依赖
└── test_main.http               # HTTP 测试文件
```

## 🛠️ 技术栈

- **框架**: FastAPI 0.117.1
- **ORM**: SQLModel 0.0.25
- **数据库**: PostgreSQL 14 + Redis 7.2
- **配置**: Pydantic Settings 2.10.1
- **依赖注入**: dependency-injector 4.48.2
- **日志**: Loguru 0.7.3
- **容器化**: Docker + Docker Compose

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone <repository-url>
cd fastapi-template
```

### 2. 启动服务

使用 Docker Compose 一键启动所有服务：

```bash
docker-compose up -d
```

这将启动：
- PostgreSQL (端口 5433)
- Redis (端口 6380)

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置应用

编辑 `config/config.yaml` 文件，配置数据库连接等信息。

### 5. 启动应用

```bash
python -m app.main --config_file config/config.yaml --host 0.0.0.0 --port 8081
```

### 6. 访问接口

- API 文档: http://localhost:8081/docs
- 健康检查: http://localhost:8081/health

## 📝 API 接口

### 健康检查

```http
GET /health
```

### 用户接口

```http
GET /api/v1/users/
POST /api/v1/users/
```

## 🔧 开发指南

### 添加新的接口

1. 在 `app/models/` 中定义数据模型
2. 在 `app/schemas/` 中定义请求/响应模型
3. 在 `app/dao/` 中实现数据访问逻辑
4. 在 `app/services/` 中实现业务逻辑
5. 在 `app/api/v1/endpoints/` 中添加路由处理

### 配置管理

应用配置通过 `config/config.yaml` 文件管理，支持：
- 数据库连接配置
- 应用运行参数
- 日志级别设置

### 依赖注入

项目使用 dependency-injector 实现依赖注入，在 `app/core/container.py` 中配置各种依赖关系。

## 🐳 Docker 部署

项目包含完整的 Docker Compose 配置，支持一键部署：

```bash
# 启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps

# 停止服务
docker-compose down
```

## 📄 许可证

MIT License