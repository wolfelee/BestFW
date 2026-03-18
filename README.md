# BestFW

一个面向小团队业务开发的全栈开发框架，包含：

- `frontend/`: Next.js App Router + TypeScript + Tailwind CSS
- `backend/`: FastAPI + SQLAlchemy async + Alembic
- `db`: PostgreSQL 17
- `API SDK`: 基于 OpenAPI 导出并生成前端 TypeScript SDK

## 环境要求

- Docker + Docker Compose
- Python 3.12+
- [`uv`](https://docs.astral.sh/uv/)
- [`bun`](https://bun.sh/)
- GNU Make

## 快速开始

### 方式一：整套服务用 Docker 启动

这是最简单的启动方式。

```bash
make dev
```

启动后默认访问地址：

- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`
- Backend Docs: `http://localhost:8000/docs`

常用停止命令：

```bash
make down
```

如果需要删除容器和卷：

```bash
make clean
```

## 本地开发

### 1. 准备环境变量

后端建议在 `backend/.env` 中配置：

```env
DATABASE_URL=postgresql+asyncpg://bestfw:bestfw_dev@localhost:5432/bestfw
SECRET_KEY=replace-this-with-a-32-character-secret
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
CORS_ORIGINS=["http://localhost:3000"]
```

前端建议在 `frontend/.env.local` 中配置：

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=BestFW
```

### 2. 只启动数据库

```bash
docker compose up -d db
```

### 3. 执行数据库迁移

```bash
make migrate
```

### 4. 启动后端

```bash
make dev-backend
```

### 5. 启动前端

```bash
make dev-frontend
```

## 常用命令

### 启动与停止

```bash
make dev          # Docker 方式启动整套服务
make up           # 后台启动整套服务
make down         # 停止容器
make clean        # 停止容器并删除卷
```

### 后端

```bash
make dev-backend  # 本地启动后端
make migrate      # 执行 Alembic 迁移
make migration msg="add_user_profile"  # 生成迁移
```

### 前端

```bash
make dev-frontend # 本地启动前端
```

### 测试

```bash
make test
make test-backend
make test-frontend
```

### 代码质量

```bash
make lint
make format
```

### OpenAPI 与 SDK

```bash
make generate-sdk
```

这个命令会：

1. 从后端导出最新的 OpenAPI schema 到 `frontend/openapi.json`
2. 基于 schema 生成前端 SDK 到 `frontend/src/generated/`

当后端接口有变更时，提交前建议执行一次。

## 项目结构

```text
.
├─ frontend/                 # Next.js 前端
│  ├─ src/app/               # 页面与路由
│  ├─ src/components/        # 组件
│  ├─ src/generated/         # OpenAPI 生成的 SDK
│  └─ src/lib/               # 前端基础设施与服务端鉴权逻辑
├─ backend/                  # FastAPI 后端
│  ├─ app/api/               # API 路由
│  ├─ app/core/              # 配置、安全、异常
│  ├─ app/db/                # 数据库会话
│  ├─ app/models/            # ORM 模型
│  ├─ app/schemas/           # Pydantic schema
│  ├─ app/services/          # 业务服务层
│  ├─ alembic/               # 数据库迁移
│  └─ tests/                 # 后端测试
├─ docker-compose.yml        # 本地开发容器编排
├─ Makefile                  # 常用开发命令入口
└─ README.md
```

## 开发约定

- 后端接口变更后，执行 `make generate-sdk`
- 数据库结构变更后，生成并提交 Alembic migration
- 提交前至少执行：

```bash
make test
make lint
```
