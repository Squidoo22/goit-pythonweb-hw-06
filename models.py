from sqlalchemy import String, ForeignKey, Float
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.sql.sqltypes import Date
from typing import List

class Base(DeclarativeBase):
    pass

class Student(Base):
    __tablename__ = 'students'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    fullname: Mapped[str] = mapped_column(String(150))
    group_id: Mapped[int] = mapped_column(ForeignKey('groups.id'))
    
    group: Mapped["Group"] = relationship(back_populates="students")
    grades: Mapped[List["Grade"]] = relationship(back_populates="student")

class Group(Base):
    __tablename__ = 'groups'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    
    students: Mapped[List["Student"]] = relationship(back_populates="group")

class Teacher(Base):
    __tablename__ = 'teachers'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    fullname: Mapped[str] = mapped_column(String(150))
    
    subjects: Mapped[List["Subject"]] = relationship(back_populates="teacher")

class Subject(Base):
    __tablename__ = 'subjects'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(175))
    teacher_id: Mapped[int] = mapped_column(ForeignKey('teachers.id'))
    
    teacher: Mapped["Teacher"] = relationship(back_populates="subjects")
    grades: Mapped[List["Grade"]] = relationship(back_populates="subject")

class Grade(Base):
    __tablename__ = 'grades'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    grade: Mapped[float] = mapped_column(Float)
    grade_date: Mapped[Date] = mapped_column(Date)
    subject_id: Mapped[int] = mapped_column(ForeignKey('subjects.id'))
    student_id: Mapped[int] = mapped_column(ForeignKey('students.id'))
    
    subject: Mapped["Subject"] = relationship(back_populates="grades")
    student: Mapped["Student"] = relationship(back_populates="grades")