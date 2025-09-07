from sqlalchemy.orm import sessionmaker
from sqlalchemy import func, desc, and_, cast, Numeric
from database import engine
from models import Student, Teacher, Subject, Grade, Group

Session = sessionmaker(bind=engine)

def select_1():
    """Знайти 5 студентів із найбільшим середнім балом з усіх предметів."""
    session = Session()
    result = session.query(
        Student.fullname,
        func.round(cast(func.avg(Grade.grade), Numeric), 2).label('avg_grade')
    ).select_from(Student).join(Grade).group_by(Student.id).order_by(desc('avg_grade')).limit(5).all()
    session.close()
    return result

def select_2(subject_id):
    """Знайти студента із найвищим середнім балом з певного предмета."""
    session = Session()
    result = session.query(
        Student.fullname,
        func.round(cast(func.avg(Grade.grade), Numeric), 2).label('avg_grade')
    ).select_from(Student).join(Grade).filter(Grade.subject_id == subject_id).group_by(Student.id).order_by(desc('avg_grade')).first()
    session.close()
    return result

def select_3(subject_id):
    """Знайти середній бал у групах з певного предмета."""
    session = Session()
    result = session.query(
        Group.name,
        func.round(cast(func.avg(Grade.grade), Numeric), 2).label('avg_grade')
    ).select_from(Grade).join(Student).join(Group).filter(Grade.subject_id == subject_id).group_by(Group.id).all()
    session.close()
    return result

def select_4():
    """Знайти середній бал на потоці (по всій таблиці оцінок)."""
    session = Session()
    result = session.query(func.round(cast(func.avg(Grade.grade), Numeric), 2).label('avg_grade')).scalar()
    session.close()
    return result

def select_5(teacher_id):
    """Знайти які курси читає певний викладач."""
    session = Session()
    result = session.query(Subject.name).filter(Subject.teacher_id == teacher_id).all()
    session.close()
    return result

def select_6(group_id):
    """Знайти список студентів у певній групі."""
    session = Session()
    result = session.query(Student.fullname).filter(Student.group_id == group_id).all()
    session.close()
    return result

def select_7(group_id, subject_id):
    """Знайти оцінки студентів у окремій групі з певного предмета."""
    session = Session()
    result = session.query(
        Student.fullname,
        Grade.grade,
        Grade.grade_date
    ).select_from(Grade).join(Student).filter(
        and_(Student.group_id == group_id, Grade.subject_id == subject_id)
    ).all()
    session.close()
    return result

def select_8(teacher_id):
    """Знайти середній бал, який ставить певний викладач зі своїх предметів."""
    session = Session()
    result = session.query(
        func.round(cast(func.avg(Grade.grade), Numeric), 2).label('avg_grade')
    ).select_from(Grade).join(Subject).filter(Subject.teacher_id == teacher_id).scalar()
    session.close()
    return result

def select_9(student_id):
    """Знайти список курсів, які відвідує певний студент."""
    session = Session()
    result = session.query(Subject.name).select_from(Grade).join(Subject).filter(Grade.student_id == student_id).distinct().all()
    session.close()
    return result

def select_10(student_id, teacher_id):
    """Список курсів, які певному студенту читає певний викладач."""
    session = Session()
    result = session.query(Subject.name).select_from(Grade).join(Subject).filter(
        and_(Grade.student_id == student_id, Subject.teacher_id == teacher_id)
    ).distinct().all()
    session.close()
    return result

if __name__ == "__main__":
    print("1. П'ять студентів із найвищим середнім балом:")
    print(select_1())
    
    print("\n4. Середній бал на потоці:")
    print(select_4())