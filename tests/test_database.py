from app import database as db
import sqlite3
from unittest.mock import patch
import pytest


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