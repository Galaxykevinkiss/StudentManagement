import pytest
from app import database as db


@pytest.fixture(autouse=True)
def test_database(monkeypatch, tmp_path):
    # 1. 创建临时数据库路径
    test_db_path = tmp_path / "test_student.db"

    # 2. 临时修改数据库路径
    monkeypatch.setattr(db, "DB_PATH", test_db_path)

    # 3. 初始化测试数据库
    db.init_db()

    # 4. 插入一条初始测试数据
    with db.get_db() as conn:
        conn.execute(
            """
            INSERT INTO students (name, age, score)
            VALUES (?, ?, ?)
            """,
            ("FixtureStudent", 20, 90)
        )

    # 5. 测试执行
    yield