from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app import database as db
from app.routers import router
import logging
from app.logger import setup_logging
from contextlib import asynccontextmanager
setup_logging()
logger = logging.getLogger(__name__)

# 创建 FastAPI 应用


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init_db()
    yield

app = FastAPI(
    title="学生管理系统 API",
    description="基于 FastAPI 和 SQLite 的学生信息管理系统",
    version="1.0.0",
    lifespan=lifespan
)
app.include_router(router)
#全局异常处理，主要负责兜底处理未被处理的普通异常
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

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "code": 422,
            "message": "参数校验失败",
            "data": None
        }
    )

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "code": exc.status_code,
            "message": exc.detail,
            "data": None
        }
    )


