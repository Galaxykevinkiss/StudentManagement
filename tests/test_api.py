
from fastapi.testclient import TestClient
from app.api_main import app
import pytest


# 1. 创建测试客户端，自动管理 FastAPI 生命周期
@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


# 2. 测试查询所有学生
def test_read_students(client):
    response = client.get("/students")

    assert response.status_code == 200

    data = response.json()

    assert data["code"] == 200
    assert isinstance(data["data"], list)

    if data["data"]:
        student = data["data"][0]
        assert "id" in student
        assert "name" in student
        assert "age" in student
        assert "score" in student


# 3. 测试查找不存在的学生
def test_read_student_not_found(client):
    response = client.get("/students/999999")

    assert response.status_code == 404

    data = response.json()

    assert data["code"] == 404
    assert data["data"] is None


# 4. 测试新增学生时参数是否合法
def test_create_student_invalid_age(client):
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


# 5. 测试新增学生
def test_create_student(client):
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


# 6. 测试新增学生时年龄参数校验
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
def test_create_student_age_validation(client, age, expected_status):
    response = client.post(
        "/students",
        json={
            "name": "TestStudent",
            "age": age,
            "score": 90
        }
    )

    assert response.status_code == expected_status


# 7. 测试完整修改学生信息
def test_update_student(client):
    # 先获取测试数据库中的学生
    response = client.get("/students")
    student_id = response.json()["data"][0]["id"]

    # 完整修改学生信息
    response = client.put(
        f"/students/{student_id}",
        json={
            "name": "UpdatedStudent",
            "age": 22,
            "score": 98
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["data"]["name"] == "UpdatedStudent"
    assert data["data"]["age"] == 22
    assert data["data"]["score"] == 98


# 8. 测试修改不存在的学生
def test_update_student_not_found(client):
    response = client.put(
        "/students/999999",
        json={
            "name": "TestStudent",
            "age": 20,
            "score": 90
        }
    )

    assert response.status_code == 404
    assert response.json()["code"] == 404


# 9. 测试局部修改学生信息
def test_patch_student(client):
    # 获取测试学生
    response = client.get("/students")
    student = response.json()["data"][0]
    student_id = student["id"]

    # 只修改成绩
    response = client.patch(
        f"/students/{student_id}",
        json={
            "score": 99
        }
    )

    assert response.status_code == 200

    data = response.json()["data"]

    assert data["score"] == 99
    assert data["name"] == student["name"]
    assert data["age"] == student["age"]


# 10. 测试局部修改不存在的学生
def test_patch_student_not_found(client):
    response = client.patch(
        "/students/999999",
        json={"score": 90}
    )

    assert response.status_code == 404
    assert response.json()["code"] == 404


# 11. 测试 PATCH 提交空数据
def test_patch_student_empty_data(client):
    response = client.patch(
        "/students/1",
        json={}
    )

    assert response.status_code == 400
    assert response.json()["code"] == 400


# 12. 测试 PATCH 字段值为 None
def test_patch_student_null_value(client):
    response = client.patch(
        "/students/1",
        json={"score": None}
    )

    assert response.status_code == 422
    assert response.json()["code"] == 422


# 13. 测试删除不存在的学生
def test_delete_student_not_found(client):
    response = client.delete("/students/999999")

    assert response.status_code == 404
    assert response.json()["code"] == 404


# 14. 测试删除学生
def test_delete_student(client):
    # 获取测试学生
    response = client.get("/students")
    student_id = response.json()["data"][0]["id"]

    # 删除学生
    response = client.delete(f"/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["data"] is None

    # 再次查询，确认学生不存在
    check_response = client.get(f"/students/{student_id}")

    assert check_response.status_code == 404


# 15. 测试平均成绩接口
def test_get_average_score(client):
    response = client.get("/students/average-score")

    assert response.status_code == 200
    assert response.json()["code"] == 200


# 16. 测试成绩排名接口
def test_get_top_students(client):
    response = client.get(
        "/students/top",
        params={"top_number": 1}
    )

    assert response.status_code == 200
    assert response.json()["code"] == 200


# 17. 测试成绩筛选接口
def test_get_score(client):
    response = client.get(
        "/students/score",
        params={"score": 80}
    )

    assert response.status_code == 200
    assert response.json()["code"] == 200
