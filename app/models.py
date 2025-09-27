from sqlalchemy import Column, Integer, String, ForeignKey, Date, Enum
from sqlalchemy.orm import relationship
from .database import Base
import enum

# ---------------- Role Enum ----------------
class UserRole(enum.Enum):
    student = "student"
    teacher = "teacher"
    admin = "admin"


# ---------------- Academic Models ----------------
class Class(Base):
    __tablename__ = "classes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)

    # Relationships
    students = relationship("Student", back_populates="student_class")
    teachers = relationship("Teacher", back_populates="teacher_class")


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    name = Column(String, nullable=False)
    age = Column(Integer)
    roll_number = Column(String, unique=True, index=True)
    class_id = Column(Integer, ForeignKey("classes.id"))

    # Relationships
    user = relationship("User", back_populates="student")
    student_class = relationship("Class", back_populates="students")
    attendance = relationship("Attendance", back_populates="student")
    marks = relationship("Marks", back_populates="student")
    assignments = relationship("Assignment", back_populates="student")


class Teacher(Base):
    __tablename__ = "teachers"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    name = Column(String, nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id"))
    class_id = Column(Integer, ForeignKey("classes.id"))

    # Relationships
    user = relationship("User", back_populates="teacher")
    teacher_class = relationship("Class", back_populates="teachers")
    teacher_subject = relationship("Subject", back_populates="teachers")
    marks = relationship("Marks", back_populates="teacher")
    attendance = relationship("Attendance", back_populates="teacher")
    assignments = relationship("Assignment", back_populates="teacher")


class Subject(Base):
    __tablename__ = "subjects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    # Relationships
    teachers = relationship("Teacher", back_populates="teacher_subject")
    marks = relationship("Marks", back_populates="subject")
    assignments = relationship("Assignment", back_populates="subject")
    attendance = relationship("Attendance", back_populates="subject")


class Attendance(Base):
    __tablename__ = "attendance"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id"))
    date = Column(Date)
    status = Column(String)  # Present / Absent

    # Relationships
    student = relationship("Student", back_populates="attendance")
    teacher = relationship("Teacher", back_populates="attendance")
    subject = relationship("Subject", back_populates="attendance")


class Marks(Base):
    __tablename__ = "marks"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id"))
    marks_obtained = Column(Integer)

    # Relationships
    student = relationship("Student", back_populates="marks")
    teacher = relationship("Teacher", back_populates="marks")
    subject = relationship("Subject", back_populates="marks")


class Assignment(Base):
    __tablename__ = "assignments"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id"))
    title = Column(String)
    description = Column(String)
    submission_status = Column(String)  # Submitted / Pending

    # Relationships
    student = relationship("Student", back_populates="assignments")
    teacher = relationship("Teacher", back_populates="assignments")
    subject = relationship("Subject", back_populates="assignments")


# ---------------- User Model ----------------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(UserRole), default=UserRole.student)

    # Relationships
    student = relationship("Student", back_populates="user", uselist=False)
    teacher = relationship("Teacher", back_populates="user", uselist=False)
