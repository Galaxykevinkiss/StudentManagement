from pydantic import BaseModel, Field

# 新增学生时的数据校验模型
class Student(BaseModel):
    name: str = Field(min_length=1, max_length=20)
    age: int = Field(gt=0, le=120)
    score: float = Field(ge=0, le=100)


# 修改学生时的数据校验模型
class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=20)
    age: int | None = Field(default=None, gt=0, le=120)
    score: float | None = Field(default=None, ge=0, le=100)

class StudentResponse(BaseModel):
    id: int
    name: str
    age: int | None = None
    score: float | int | None = None

class StudentListResponse(BaseModel):
    code: int
    message: str
    data: list[StudentResponse]

class StudentDetailResponse(BaseModel):
    code: int
    message: str
    data: StudentResponse