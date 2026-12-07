import sqlite3
from pathlib import Path
from contextlib import contextmanager
import logging
from app.config import settings

logger = logging.getLogger(__name__)

# 获取项目根目录
BASE_DIR = Path(__file__).resolve().parent.parent

# 获取数据库路径
DB_PATH = Path(settings.database_path)

# 如果是相对路径，则以项目根目录为基准
if not DB_PATH.is_absolute():
    DB_PATH = BASE_DIR / DB_PATH

# 1. 创建数据库连接
def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# 2. 初始化数据库和数据表
def init_db():
    with get_db() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            score REAL
        )
        """)
# 获取数据库连接并管理数据库操作
@contextmanager
def get_db():
    conn = get_connection()
    try:
        yield conn     #暂时把连接交出去，等外部代码执行完，再继续执行后面的代码
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

# 3. 查询所有学生
def get_all_students():
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")  # 执行查询
        rows = cursor.fetchall()                  # 获取所有查询结果                            # 关闭数据库连接
        return [dict(row) for row in rows]        # 将查询结果转换为字典列表返回

# 4. 根据id查询学生
def get_student(id):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students WHERE id = ?", (id,))
        row = cursor.fetchone()
        if row is None:     #若该id对应的学生不存在，row=None dict(None)会报错
            return None
        return dict(row)

# 5. 新增学生
def insert_student(name, age, score):
    try:
        with get_db() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO students (name, age, score) VALUES (?, ?, ?)""",
                (name, age, score)
            )
            new_id = cursor.lastrowid
            logger.info(f"学生添加成功：id={new_id}, name={name}")
            return new_id

    except sqlite3.Error:
        raise

def update_student(id,name,age,score):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""UPDATE students SET name = ?, age = ?, score = ? WHERE ID=?""", (name, age, score, id))
        affected_rows = cursor.rowcount
        return affected_rows > 0

def patch_student(id, data):
    with get_db() as conn:
        cursor = conn.cursor()
        # 只允许修改这三个字段
        allowed_fields = {"name", "age", "score"}
        # 获取真正需要修改的字段
        fields = {
            key: value
            for key, value in data.items()
            if key in allowed_fields
        }
        if not fields:
            return False
        # 动态生成 SET 部分
        set_clause = ", ".join(
            f"{key} = ?" for key in fields
        )
        values = list(fields.values())
        values.append(id)
        sql = f"""
            UPDATE students
            SET {set_clause}
            WHERE id = ?
        """
        cursor.execute(sql, values)
        affected_rows = cursor.rowcount
        return affected_rows > 0

def delete_student(id):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""DELETE FROM students WHERE ID = ?""", (id,))
        affected_rows = cursor.rowcount
        return affected_rows > 0

# 7. 查询所有学生的平均成绩
def get_average_score():
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT AVG(score) FROM students")
        row = cursor.fetchone()
        return row[0]

# 7. 查询 TOP 成绩的学生
def get_top_students(top_number):
    with get_db() as conn:
        cursor = conn.cursor()
        sql = """
            SELECT name, score
            FROM students
            ORDER BY score DESC
            LIMIT ?
        """
        cursor.execute(sql, (top_number,))
        rows = cursor.fetchall()
        return [dict(row) for row in rows]

# 8. 查询成绩大于指定分数的学生
def get_score(score):
    with get_db() as conn:
        cursor = conn.cursor()
        sql = """
            SELECT name, score
            FROM students
            WHERE score > ?
            ORDER BY score DESC
        """
        cursor.execute(sql, (score,))
        rows = cursor.fetchall()
        return [dict(row) for row in rows]


# 学生信息模糊查询
def get_by_keywords(keywords):
    with get_db() as conn:
        cursor = conn.cursor()

        sql = """
            SELECT *
            FROM students
            WHERE name LIKE ?
        """
        cursor.execute(sql, (f"%{keywords}%",))
        rows = cursor.fetchall()
        return [dict(row) for row in rows]

# 单独运行 database.py 时初始化数据库
if __name__ == "__main__":
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        print([dict(row) for row in rows])

    print("数据库连接已关闭")

