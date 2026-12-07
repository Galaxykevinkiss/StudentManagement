# StudentManagement

一个基于 Python、FastAPI 和 SQLite 开发的学生信息管理系统，提供学生信息的增删改查、成绩统计和条件查询等功能。

## Features

- 学生信息新增、查询、修改和删除
- 根据学生姓名进行模糊查询
- 根据成绩筛选学生
- 查询成绩排名靠前的学生
- 计算学生平均成绩
- 使用 Pydantic 进行请求参数校验
- 统一 API 响应格式
- 日志记录与全局异常处理
- 使用 Pytest 进行自动化测试
- 使用 Pydantic Settings 进行统一配置管理
- 支持通过环境变量和 `.env` 文件管理项目配置
- 支持开发环境与生产环境配置切换
- 开发环境与生产环境使用不同的数据库文件

## Technologies

- Python
- FastAPI
- SQLite
- Pydantic
- Pydantic Settings
- Pytest
- Git / GitHub

## Project Structure

```text
StudentManagement/
├── app/
│   ├── api_main.py
│   ├── config.py
│   ├── database.py
│   ├── logger.py
│   ├── responses.py
│   ├── routers.py
│   ├── schemas.py
│   └── services.py
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   ├── test_basic.py
│   ├── test_services.py
│   └── test_database.py
├── exercises/
├── logs/
├── .env.example
├── .gitignore
├── requirements.txt
├── main.py
├── manager.py
└── README.md
```

主要模块说明：

- `api_main.py`：创建 FastAPI 应用，管理应用生命周期和全局异常处理
- `config.py`：统一管理项目配置
- `database.py`：负责 SQLite 数据库连接和数据库操作
- `logger.py`：负责日志初始化和管理
- `routers.py`：定义 API 路由
- `schemas.py`：定义 Pydantic 数据模型和请求参数校验
- `services.py`：处理业务逻辑，连接路由层与数据库层
- `responses.py`：统一 API 响应格式
- `tests/`：存放自动化测试代码
- `.env.example`：环境变量配置模板
- `.env`：本地实际配置文件，不提交到 GitHub

## Installation

### 1. 克隆项目

```bash
git clone <your-repository-url>
cd StudentManagement
```

### 2. 创建虚拟环境

```bash
python -m venv .venv
```

激活虚拟环境：

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

安装测试依赖：

```bash
pip install pytest pytest-cov
```

### 4. 配置环境变量

复制 `.env.example` 文件，并重命名为 `.env`。

Windows PowerShell：

```powershell
Copy-Item .env.example .env
```

根据实际运行环境修改 `.env` 中的配置。

开发环境配置示例：

```env
APP_NAME=学生管理系统 API
APP_DESCRIPTION=基于 FastAPI 和 SQLite 的学生信息管理系统
APP_VERSION=1.0.0

APP_ENV=development
DB_PATH=data/dev_student.db

LOG_LEVEL=INFO
LOG_PATH=logs/app.log
```

注意：

- `.env` 用于保存本地实际配置。
- `.env.example` 用于提供配置模板。
- `.env` 已加入 `.gitignore`，不会提交到 GitHub。
- 系统环境变量的优先级高于 `.env` 文件。
- 不要将包含真实配置或敏感信息的 `.env` 文件上传到 GitHub。

### 5. 环境变量说明

| 配置项 | 说明 | 默认值 |
|---|---|---|
| APP_NAME | FastAPI 应用名称 | 学生管理系统 API |
| APP_DESCRIPTION | 应用描述 | 基于 FastAPI 和 SQLite 的学生信息管理系统 |
| APP_VERSION | 应用版本 | 1.0.0 |
| APP_ENV | 当前运行环境 | development |
| DB_PATH | 开发环境数据库路径 | data/dev_student.db |
| LOG_LEVEL | 日志级别配置项 | INFO |
| LOG_PATH | 日志文件路径 | logs/app.log |

## Environment Configuration

项目通过 `APP_ENV` 区分开发环境和生产环境。

### 1. Development

开发环境配置：

```env
APP_ENV=development
DB_PATH=data/dev_student.db
```

开发环境特点：

- 使用 `data/dev_student.db` 作为数据库文件。
- 日志级别设置为 DEBUG。
- 启动时支持自动重载，方便开发和调试。

### 2. Production

生产环境配置：

```env
APP_ENV=production
```

生产环境特点：

- 使用 `data/prod_student.db` 作为数据库文件。
- 日志级别设置为 INFO。
- 启动时不使用自动重载。

**数据库路径说明：**

项目通过 `database_path` 属性根据当前运行环境选择数据库路径：

| 运行环境 | 数据库路径 |
|---|---|
| development | `data/dev_student.db` |
| production | `data/prod_student.db` |

生产环境下，数据库路径由配置逻辑直接指定为 `data/prod_student.db`，不使用 `DB_PATH` 的值。

## Run

在项目根目录执行启动命令。

### Development

```bash
uvicorn app.api_main:app --reload
```

### Production

```bash
uvicorn app.api_main:app
```

启动后访问：

- API 服务：[http://127.0.0.1:8000](http://127.0.0.1:8000)
- Swagger 文档：[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- ReDoc 文档：[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Run Tests

运行全部测试：

```bash
python -m pytest -v
```

查看测试覆盖率：

```bash
python -m pytest --cov=app --cov-report=html
```

测试报告生成后，可以打开 `htmlcov/index.html` 查看详细覆盖率。

## API Features

| Method | Endpoint | Description |
|---|---|---|
| GET | `/students` | 查询所有学生 |
| GET | `/students/{student_id}` | 查询指定学生 |
| POST | `/students` | 新增学生 |
| PUT | `/students/{student_id}` | 完整修改学生 |
| PATCH | `/students/{student_id}` | 部分修改学生 |
| DELETE | `/students/{student_id}` | 删除学生 |
| GET | `/students/search` | 姓名模糊查询 |
| GET | `/students/average-score` | 查询平均成绩 |
| GET | `/students/top` | 查询成绩排名 |
| GET | `/students/score` | 按成绩筛选学生 |

## Project Notes

本项目主要用于 Python 后端开发学习，涉及以下内容：

- Python 基础与面向对象编程
- FastAPI 路由与请求处理
- Pydantic 数据校验
- SQLite 数据库操作
- 分层架构设计
- 日志与异常处理
- Pytest 自动化测试
- Mock 与测试隔离
- 环境变量与配置管理
- Git 版本控制

