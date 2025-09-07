from faker import Faker
from sqlalchemy.orm import sessionmaker
from database import engine
from models import Group, Teacher, Subject, Student, Grade
import random
from datetime import datetime, timedelta

fake = Faker('uk_UA')
Session = sessionmaker(bind=engine)

def create_groups(session):
    groups = []
    group_names = ['ПІ-21', 'КН-21', 'ІС-21']
    
    for name in group_names:
        group = Group(name=name)
        groups.append(group)
        session.add(group)
    
    session.commit()
    return groups

def create_teachers(session):
    teachers = []
    
    for _ in range(random.randint(3, 5)):
        teacher = Teacher(fullname=fake.name())
        teachers.append(teacher)
        session.add(teacher)
    
    session.commit()
    return teachers

def create_subjects(session, teachers):
    subjects = []
    subject_names = [
        'Математика', 'Фізика', 'Хімія', 'Програмування', 
        'Бази даних', 'Алгоритми', 'Англійська мова', 'Філософія'
    ]
    
    for name in subject_names[:random.randint(5, 8)]:
        subject = Subject(
            name=name,
            teacher_id=random.choice(teachers).id
        )
        subjects.append(subject)
        session.add(subject)
    
    session.commit()
    return subjects

def create_students(session, groups):
    students = []
    
    for _ in range(random.randint(30, 50)):
        student = Student(
            fullname=fake.name(),
            group_id=random.choice(groups).id
        )
        students.append(student)
        session.add(student)
    
    session.commit()
    return students

def create_grades(session, students, subjects):
    start_date = datetime.now() - timedelta(days=365)
    
    for student in students:
        for subject in subjects:
            # Кожен студент отримує від 1 до 20 оцінок з кожного предмета
            num_grades = random.randint(1, 20)
            
            for _ in range(num_grades):
                grade = Grade(
                    grade=round(random.uniform(60, 100), 1),
                    grade_date=fake.date_between(start_date=start_date, end_date='today'),
                    subject_id=subject.id,
                    student_id=student.id
                )
                session.add(grade)
    
    session.commit()

def seed_database():
    session = Session()
    
    try:
        print("Створення груп...")
        groups = create_groups(session)
        
        print("Створення викладачів...")
        teachers = create_teachers(session)
        
        print("Створення предметів...")
        subjects = create_subjects(session, teachers)
        
        print("Створення студентів...")
        students = create_students(session, groups)
        
        print("Створення оцінок...")
        create_grades(session, students, subjects)
        
        print("База даних успішно заповнена!")
        
    except Exception as e:
        print(f"Помилка: {e}")
        session.rollback()
    finally:
        session.close()

if __name__ == "__main__":
    seed_database()
