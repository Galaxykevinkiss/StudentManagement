from pydantic import BaseModel
# 统一成功响应格式
def success_response(data=None, message="success", code=200):
    return {
        "code": code,
        "message": message,
        "data": data
    }
