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
- 日志记录与异常处理
- 使用 Pytest 进行自动化测试

## Technologies

- Python
- FastAPI
- SQLite
- Pydantic
- Pytest
- Git / GitHub

## Project Structure

```text
StudentManagement/
├── app/
│   ├── api_main.py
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
├── .gitignore
├── main.py
├── manager.py
└── README.md
```

## Installation

```bash
pip install fastapi uvicorn pytest pytest-cov
```

## Run

在项目根目录执行：

```bash
uvicorn app.api_main:app --reload
```

启动后访问：

- API 服务：http://127.0.0.1:8000
- Swagger 文档：http://127.0.0.1:8000/docs

## Run Tests

```bash
python -m pytest -v
```

查看测试覆盖率：

```bash
python -m pytest --cov=app --cov-report=html
```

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
