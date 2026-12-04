from fastapi.testclient import TestClient
from app.api_main import app
from app import database as db
import sqlite3
from unittest.mock import patch
import pytest

client = TestClient(app)

#测试查询所有学生
def test_read_students():
    response = client.get("/students")

    assert response.status_code == 200

#测试查找学号不存在的学生
def test_read_student_not_found():
    response = client.get("/students/999999")

    assert response.status_code == 404

    data = response.json()

    assert data["code"] == 404
    assert data["data"] is None

#测试新增学生时判断参数是否合法
def test_create_student_invalid_age():
    response = client.post(
        "/students",
        json={
            "name": "TestStudent",
            "age": "hello",
            "score": 90
        }
    )
    assert response.status_code == 422
    data = response.json()
    assert data["code"] == 422
    assert data["message"] == "参数校验失败"
    assert data["data"] is None

#测试新增学生
def test_create_student():
    response = client.post(
        "/students",
        json={
            "name": "PytestStudent",
            "age": 20,
            "score": 95
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["code"] == 201
    assert data["data"]["name"] == "PytestStudent"
    student_id = data["data"]["id"]
    check_response = client.get(f"/students/{student_id}")
    assert check_response.status_code == 200
    assert check_response.json()["data"]["name"] == "PytestStudent"



@pytest.mark.parametrize(
    "age, expected_status",
    [
        (18, 201),
        (1, 201),
        (120, 201),
        (0, 422),
        (-1, 422),
        (121, 422),
        ("hello", 422),
    ]
)
def test_create_student_age_validation(age, expected_status):
    response = client.post(
        "/students",
        json={
            "name": "TestStudent",
            "age": age,
            "score": 90
        }
    )

    assert response.status_code == expected_status


#测试修改学生信息
def test_update_student():
    # 1. 获取测试数据库中的学生
    response = client.get("/students")
    student_id = response.json()["data"][0]["id"]
    # 2. 完整修改学生信息
    response = client.put(
        f"/students/{student_id}",
        json={
            "name": "UpdatedStudent",
            "age": 22,
            "score": 98
        }
    )
    # 3. 检查响应
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["name"] == "UpdatedStudent"
    assert data["data"]["age"] == 22
    assert data["data"]["score"] == 98


#测试局部修改学生信息
def test_patch_student():
    # 1. 获取测试学生
    response = client.get("/students")
    student = response.json()["data"][0]
    student_id = student["id"]
    # 2. 只修改成绩
    response = client.patch(
        f"/students/{student_id}",
        json={
            "score": 99
        }
    )
    # 3. 检查响应
    assert response.status_code == 200
    data = response.json()["data"]
    assert data["score"] == 99
    assert data["name"] == student["name"]
    assert data["age"] == student["age"]


def test_delete_student():
    # 1. 获取测试学生
    response = client.get("/students")
    student_id = response.json()["data"][0]["id"]

    # 2. 删除学生
    response = client.delete(f"/students/{student_id}")

    # 3. 检查删除响应
    assert response.status_code == 200
    assert response.json()["data"] is None

    # 4. 再次查询，确认学生不存在
    check_response = client.get(f"/students/{student_id}")

    assert check_response.status_code == 404


def test_get_average_score():
    print("当前数据库路径：", db.DB_PATH)

    students = db.get_all_students()
    print("当前数据库中的学生：", students)

    result = db.get_average_score()
    print("平均成绩：", result)

    assert result == 90

def test_get_top_students():
    result = db.get_top_students(1)

    assert len(result) == 1
    assert result[0]["name"] == "FixtureStudent"
    assert result[0]["score"] == 90

def test_get_score():
    result = db.get_score(80)

    assert len(result) == 1
    assert result[0]["name"] == "FixtureStudent"
    assert result[0]["score"] == 90

def test_insert_student_database_error():
    with patch(
        "app.database.get_db",
        side_effect=sqlite3.OperationalError("模拟数据库错误")
    ):
        with pytest.raises(
            sqlite3.OperationalError,
            match="模拟数据库错误"
        ):
            db.insert_student("ErrorStudent", 20, 90)


def test_get_db_rollback():
    with pytest.raises(sqlite3.OperationalError):
        with db.get_db() as conn:
            # 先插入一条数据
            conn.execute(
                """
                INSERT INTO students (name, age, score)
                VALUES (?, ?, ?)
                """,
                ("RollbackStudent", 20, 85)
            )

            # 故意执行错误 SQL，触发异常
            conn.execute(
                "INSERT INTO students_test (name) VALUES ('Error')"
            )

    # 验证刚才插入的数据已经回滚
    students = db.get_all_students()

    assert not any(
        student["name"] == "RollbackStudent"
        for student in students
    )


def test_patch_student_no_valid_fields():
    result = db.patch_student(
        1,
        {"gender": "male"}
    )

    assert result is False


@pytest.mark.parametrize(
    "keyword, expected_status",
    [
        ("Tom", 200), #正常查询
        ("To",200), #部分匹配
        ("",422) #空关键字
    ]
)
def test_get_by_keywords(keyword, expected_status):
    response = client.get(
        "/students/search",
        params={"keywords": keyword}
    )
    assert response.status_code == expected_status
    if expected_status == 200:
        data = response.json()
        assert data["code"] == 200
        assert isinstance(data["data"], list)

        for student in data["data"]:
            assert keyword.lower() in student["name"].lower()