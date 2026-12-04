from app import database as db
import logging

logger = logging.getLogger(__name__)

# 1. 查询所有学生
def get_all_students():
    return db.get_all_students()


# 2. 根据 ID 查询学生
def get_student(student_id):
    return db.get_student(student_id)


# 3. 新增学生
def create_student(name, age, score):
    return db.insert_student(name, age, score)


# 4. 修改学生
def update_student(student_id, name, age, score):
    success = db.update_student(
        student_id,
        name,
        age,
        score
    )
    if not success:
        return None
    return db.get_student(student_id)


# 5. 删除学生
def delete_student(student_id):
    return db.delete_student(student_id)

# 6. 局部修改学生信息
def patch_student(student_id, data):
    success = db.patch_student(student_id, data)
    if not success:
        return None
    return db.get_student(student_id)

# 查询所有学生的平均成绩
def get_average_score():
    return db.get_average_score()

#查询top成绩的学生
def get_top_students(top_number):
    return db.get_top_students(top_number)

#查询成绩大于指定分数的学生
def get_score(score):
    return db.get_score(score)


# 学生信息模糊查询
def get_by_keywords(keywords):
    return db.get_by_keywords(keywords)

# Day26 Git分支测试
def git_branch_test():
    return "这是dev分支的新版本"

