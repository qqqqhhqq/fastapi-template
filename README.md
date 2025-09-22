



```bash
myproject/
├── app/                           # 应用包（生产代码）
│   ├── main.py                    # FastAPI 实例 & 注册路由（入口）
│   ├── core/                      
│   │   ├── config.py              # 配置（Pydantic BaseSettings, 从 .env 读取）
│   │   ├── logger.py              # 日志配置
│   │   ├── security.py            # 安全相关（JWT, OAuth helpers）
│   │   └── events.py              # startup/shutdown 事件处理
│   ├── api/
│   │   └── v1/
│   │       ├── api.py             # 把子路由汇总到一个 router
│   │       └── endpoints/
│   │           ├── items.py       # 若干 endpoint（路由 handler）
│   │           └── users.py
│   ├── models/                     # **DB ORM 模型**（SQLAlchemy / Tortoise）
│   │   └── user.py
│   ├── schemas/                    # Pydantic 模型（请求/响应 DTO）
│   │   └── user.py
│   ├── crud/                       # 数据访问抽象（增删改查）
│   │   └── user.py
│   ├── services/                   # 业务逻辑（AI 推理、外部 API 封装）
│   │   └── ai_service.py
│   ├── db/
│   │   ├── base.py                 # Base metadata / ORM base
│   │   ├── session.py              # Session/engine 创建 & get_db 依赖
│   │   └── init_db.py              # migration / 初始数据脚本
│   ├── deps.py                     # 常用依赖函数（get_db、get_current_user 等）
│   ├── utils/                      # 公共工具函数（分页、缓存工具）
│   └── templates/                  # HTML 模板 (Jinja2)
│
├── alembic/                        # 如果用 SQLAlchemy + Alembic 做迁移
├── migrations/                      # 若用其他迁移工具
├── tests/
│   ├── conftest.py                 # pytest fixtures（测试 DB, client）
│   └── test_users.py
│
├── scripts/                        # 启动/维护脚本（数据填充、备份）
├── docker/
│   └── Dockerfile                  # Dockerfile 或放在 repo 根
├── docker-compose.yml
├── requirements.txt / pyproject.toml
├── .env                            # 环境变量（不要提交到 git）
├── README.md
└── Makefile / tasks.py

```