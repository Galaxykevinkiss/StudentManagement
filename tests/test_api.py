from fastapi.testclient import TestClient
from app.api_main import app
import pytest
from unittest.mock import patch

client = TestClient(app)

#测试查询所有学生
def test_read_students():
    response = client.get("/students")
    assert response.status_code == 200  # HTTP 状态码是否正确
    data = response.json()
    # 返回的数据结构是否正确
    assert data["code"] == 200
    assert data["message"] == "success"
    # data 是否为列表
    assert isinstance(data["data"], list)


#测试查询平均成绩
def test_get_average_score():
    response = client.get("/students/average-score")
    assert response.status_code == 200
    data = response.json()
    assert data["code"] == 200
    assert "average_score" in data["data"]
    assert isinstance(data["data"]["average_score"], (int, float))

#测试查询top成绩的学生
@pytest.mark.parametrize(
    "top_number, expected_status",
    [
        (3, 200), #正常查询

        (1, 200),    # 最小合法值
        (100, 200),  # 最大合法值
        (101,422),
        (0,422)
    ]
)
def test_get_top_students(top_number, expected_status):
    response = client.get("/students/top",params={"top_number":top_number})
    assert response.status_code == expected_status
    data = response.json()
    assert data["code"] == expected_status
    if expected_status == 200:
        assert isinstance(data["data"], list)
        assert len(data["data"]) <= top_number


##测试查询成绩大于指定值的学生信息
@pytest.mark.parametrize(
    "score, expected_status",
    [
        (85, 200),  # 正常查询

        (0, 200),  # 最小合法值
        (100, 200),  # 最大合法值
        (101, 422),
        (-1, 422)
    ]
)
def test_get_score(score,expected_status):
    response = client.get("/students/score",params={"score":score})
    assert response.status_code == expected_status
    data = response.json()
    assert data["code"] == expected_status
    if expected_status == 200:
        assert isinstance(data["data"], list)
        for student in data["data"]:
            assert student["score"] > score

# 测试模糊查询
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


# 测试新增学生信息时判断age字段是否合法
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

# 测试新增学生信息时判断score字段是否合法
@pytest.mark.parametrize(
    "score, expected_status",
    [
        (0, 201),
        (100, 201),
        (-1, 422),
        (101, 422),
        ("hello", 422),
    ]
)
def test_create_student_score_validation(score, expected_status):
    response = client.post(
        "/students",
        json={
            "name": "TestStudent",
            "age": 25,
            "score": score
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

# 修改不存在的学生信息
def test_update_student_not_found():
    # 1. 获取测试数据库中的学生
    student_id = 999999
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
    assert response.status_code == 404
    data = response.json()
    assert data["code"] == 404
    assert data["message"] == "Student not found"
    assert data["data"] is None


# 测试删除学生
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

# 测试删除不存在的学生
def test_delete_student_not_found():
    student_id = 999999
    # 2. 删除学生
    response = client.delete(f"/students/{student_id}")
    # 3. 检查删除响应
    assert response.status_code == 404
    data = response.json()
    assert data["code"] == 404
    assert data["message"] == "Student not found"
    assert data["data"] is None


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


# 测试局部修改学生信息时，不提供参数
def test_patch_student_no_fields():
    student_id = 1

    response = client.patch(
        f"/students/{student_id}",
        json={}
    )

    assert response.status_code == 400

    data = response.json()
    assert data["code"] == 400
    assert data["message"] == "No fields provided"
    assert data["data"] is None

# 测试局部修改学生信息时，参数为null
def test_patch_student_null():
    student_id = 1

    response = client.patch(
        f"/students/{student_id}",
        json={
            "score": None
        }
    )
    assert response.status_code == 422
    data = response.json()
    assert data["code"] == 422
    assert data["message"] == "Fields cannot be null"
    assert data["data"] is None


# 测试局部修改不存在的学生信息
def test_patch_student_not_found():
    # 1. 获取测试学生
    student_id = 99999
    # 2. 只修改成绩
    response = client.patch(
        f"/students/{student_id}",
        json={
            "score": 99
        }
    )
    # 3. 检查响应
    assert response.status_code == 404
    data = response.json()
    assert data["code"] == 404
    assert data["message"] == "Student not found"
    assert data["data"] is None

# 测试 500 全局异常处理
def test_500_error(monkeypatch):
    # 关闭 debug
    monkeypatch.setattr(app, "debug", False)

    # 清除旧的中间件栈，让它根据新的 debug 值重新创建
    monkeypatch.setattr(app, "middleware_stack", None)

    with patch(
        "app.routers.svc.get_all_students",
        side_effect=Exception("模拟服务器异常")
    ):
        with TestClient(app, raise_server_exceptions=False) as test_client:
            response = test_client.get("/students")

    assert response.status_code == 500

    data = response.json()
    assert data["code"] == 500
    assert data["message"] == "Internal Server Error"
    assert data["data"] is None