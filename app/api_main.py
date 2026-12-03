
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from app import database as db
from app.routers import router
from app.logger import setup_logging


# 1. 初始化日志系统
setup_logging()
logger = logging.getLogger(__name__)


# 2. 定义项目生命周期
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 项目启动时初始化数据库
    db.init_db()

    yield

    # 项目关闭时执行清理操作
    logger.info("学生管理系统 API 已关闭")


# 3. 创建 FastAPI 应用
app = FastAPI(
    title="学生管理系统 API",
    description="基于 FastAPI 和 SQLite 的学生信息管理系统",
    version="1.0.0",
    lifespan=lifespan
)


# 4. 注册路由
app.include_router(router)


# 5. 全局异常处理：服务器内部错误
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception(
        f"请求处理失败：{request.method} {request.url.path}"
    )

    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "message": "Internal Server Error",
            "data": None
        }
    )


# 6. 全局异常处理：请求参数校验错误
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "code": 422,
            "message": "参数校验失败",
            "data": None
        }
    )


# 7. 全局异常处理：HTTP 错误
@app.exception_handler(HTTPException)
async def http_exception_handler(
    request: Request,
    exc: HTTPException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "code": exc.status_code,
            "message": exc.detail,
            "data": None
        }
    )
