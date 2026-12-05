from fastapi import APIRouter, HTTPException, Path, Query
from app import services as svc
from app.responses import success_response
from app.schemas import (
    Student,
    StudentUpdate,
    StudentResponse,
    StudentListResponse,
    StudentDetailResponse
)


router = APIRouter()


# 1. 查询
@router.get(
    "/students",
    tags=["学生查询"],
    summary="查询所有学生",
    description="获取学生管理系统中所有学生的信息。",
    response_model=StudentListResponse
)
def get_students():
    students = svc.get_all_students()
    return success_response(data=students)

# 查询所有学生的平均成绩
@router.get("/students/average-score",
    tags=["学生查询"],
    summary="查询所有学生的平均成绩",
    description="获取学生管理系统中所有学生的平均成绩。")
def get_average_score():
    result = svc.get_average_score()
    return success_response(data={"average_score": result})

# 查询 TOP 成绩的学生
@router.get("/students/top",
    tags=["学生查询"],
    summary="查询top成绩的学生",
    description="获取学生管理系统中top成绩的学生。")
def get_top_students(top_number: int = Query(gt=0, le=100)):
    students = svc.get_top_students(top_number)
    return success_response(data=students)

#查询大于指定成绩的学生
@router.get("/students/score",
    tags=["学生查询"],
    summary="查询大于指定成绩的学生",
    description="获取学生管理系统中大于指定成绩的学生。")
def get_score(score: float = Query(ge=0, le=100)):
    students = svc.get_score(score)
    return success_response(data=students)

@router.get(
    "/students/search",
    tags=["学生查询"],
    summary="学生姓名模糊查询",
    description="查询姓名中包含关键词的学生"
)
def get_by_keywords(keywords: str = Query(min_length=1)):
    students = svc.get_by_keywords(keywords)
    return success_response(data=students)

# 根据 ID 查询学生
@router.get(
    "/students/{student_id}",
    tags=["学生查询"],
    summary="根据 ID 查询学生",
    description="根据学生 ID 查询指定学生的详细信息。如果学生不存在，返回 404 错误。",
    response_model=StudentDetailResponse,
    responses={
        404: {
            "description": "Student not found"
        }
    }
)
def get_student(student_id: int):
    student = svc.get_student(student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return success_response(student)


# 3. 新增学生
@router.post(
    "/students",
    status_code=201,
    tags=["学生管理"],
    summary="新增学生",
    description="创建一条新的学生记录，需要提供姓名、年龄和成绩。",
    response_model=StudentDetailResponse
)
def create_student(student: Student):
    new_id = svc.create_student(
        student.name,
        student.age,
        student.score
    )

    return success_response(
        data={
            "id": new_id,
            "name": student.name,
            "age": student.age,
            "score": student.score
        },
        message="Student created successfully",
        code=201
    )


# 4. 完整修改学生信息
@router.put(
    "/students/{student_id}",
    tags=["学生管理"],
    summary="完整修改学生信息",
    description="根据学生 ID 完整更新学生的姓名、年龄和成绩，所有字段均为必填项。",
    responses={
        404: {
            "description": "Student not found"
        }
    }
)
def update_student(student_id: int, student: Student):
    updated_student = svc.update_student(
        student_id,
        student.name,
        student.age,
        student.score
    )

    if updated_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return success_response(
        data=updated_student,
        message="Student updated successfully"
    )


# 5. 删除学生
@router.delete(
    "/students/{student_id}",
    tags=["学生管理"],
    summary="删除学生",
    description="根据学生 ID 删除指定学生记录。如果学生不存在，返回 404 错误。",
    responses={
        404: {
            "description": "Student not found"
        }
    }
)
def delete_student(student_id: int):
    success = svc.delete_student(student_id)

    if not success:
        raise HTTPException(status_code=404, detail="Student not found")

    return success_response(
        data=None,
        message="Student deleted successfully"
    )


# 6. 局部修改学生信息
@router.patch(
    "/students/{student_id}",
    tags=["学生管理"],
    summary="局部修改学生信息",
    description="根据学生 ID 修改指定字段，只需要提交需要修改的信息，不需要提供全部字段。",
    responses={
        404: {
            "description": "Student not found"
        }
    }
)
def patch_student(student_id: int, student: StudentUpdate):
    update_data = student.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(status_code=400, detail="No fields provided")

    if any(value is None for value in update_data.values()):
        raise HTTPException(status_code=422, detail="Fields cannot be null")

    updated_student = svc.patch_student(student_id, update_data)

    if updated_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return success_response(
        data=updated_student,
        message="Student partially updated successfully"
    )

