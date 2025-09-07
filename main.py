from database import create_tables, SessionLocal
from seed import seed_database
from my_select import *
from models import Student

def main():
    create_tables()
    
    # Перевіряємо чи база даних вже заповнена
    session = SessionLocal()
    student_count = session.query(Student).count()
    session.close()
    
    if student_count == 0:
        print("База даних порожня. Заповнюємо тестовими даними...")
        seed_database()
    else:
        print(f"База даних вже містить {student_count} студентів.")
    
    print("\n=== Результати запитів ===")
    
    print("1. П'ять студентів із найвищим середнім балом:")
    for student in select_1():
        print(f"  {student[0]}: {student[1]}")
    
    print(f"\n4. Середній бал на потоці: {select_4()}")
    
    print("\n6. Студенти першої групи:")
    for student in select_6(1):
        print(f"  {student[0]}")

if __name__ == "__main__":
    main()