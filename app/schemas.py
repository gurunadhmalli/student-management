from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date
from enum import Enum

# ----------------- Role Enum -----------------
class UserRole(str, Enum):
    student = "student"
    teacher = "teacher"
    admin = "admin"

# ----------------- User Schemas -----------------
class UserBase(BaseModel):
    username: str
    email: EmailStr
    role: UserRole  # Enforced as Enum

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int

    class Config:
        from_attributes = True  # Pydantic v2 compatibility

# ----------------- Students -----------------
class StudentBase(BaseModel):
    name: str
    roll_number: str
    class_id: int
    age: Optional[int] = None

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    name: Optional[str]
    roll_number: Optional[str]
    class_id: Optional[int]
    age: Optional[int]

class Student(StudentBase):
    id: int
    class Config:
        from_attributes = True

class StudentResponse(Student):
    class Config:
        from_attributes = True

# ----------------- Teachers -----------------
class TeacherBase(BaseModel):
    name: str
    subject_id: int
    class_id: int

class TeacherCreate(TeacherBase):
    pass

class TeacherUpdate(BaseModel):
    name: Optional[str]
    subject_id: Optional[int]
    class_id: Optional[int]

class Teacher(TeacherBase):
    id: int
    class Config:
        from_attributes = True

class TeacherResponse(Teacher):
    class Config:
        from_attributes = True

# ----------------- Classes -----------------
class ClassBase(BaseModel):
    name: str

class ClassCreate(ClassBase):
    pass

class ClassUpdate(BaseModel):
    name: Optional[str]

class Class(ClassBase):
    id: int
    class Config:
        from_attributes = True

class ClassResponse(Class):
    students: List["StudentResponse"] = []
    teachers: List["TeacherResponse"] = []
    class Config:
        from_attributes = True

# ----------------- Subjects -----------------
class SubjectBase(BaseModel):
    name: str

class SubjectCreate(SubjectBase):
    pass

class SubjectUpdate(BaseModel):
    name: Optional[str]

class Subject(SubjectBase):
    id: int
    class Config:
        from_attributes = True

class SubjectResponse(Subject):
    teachers: List["TeacherResponse"] = []
    marks: List["MarksResponse"] = []
    class Config:
        from_attributes = True

# ----------------- Attendance -----------------
class AttendanceBase(BaseModel):
    student_id: int
    subject_id: int
    status: str
    date: date
    teacher_id: Optional[int]

class AttendanceCreate(AttendanceBase):
    pass

class AttendanceUpdate(BaseModel):
    student_id: Optional[int]
    subject_id: Optional[int]
    # teacher_id: Optional[int]
    status: Optional[str]
    date: Optional[date]

class Attendance(AttendanceBase):
    id: int
    class Config:
        from_attributes = True

class AttendanceResponse(Attendance):
    student: Optional["StudentResponse"] = None
    teacher: Optional["TeacherResponse"] = None
    subject: Optional["SubjectResponse"] = None
    class Config:
        from_attributes = True

# ----------------- Marks -----------------
class MarksBase(BaseModel):
    student_id: int
    subject_id: int
    marks_obtained: int
    teacher_id: Optional[int]  # keep optional

class MarksCreate(MarksBase):
    pass  # student_id required

class MarksUpdate(BaseModel):
    student_id: Optional[int]
    subject_id: Optional[int]
    marks_obtained: Optional[int]
    teacher_id: Optional[int]

class Marks(MarksBase):
    id: int
    student_id: Optional[int] = None  # <-- allow null in response
    subject_id: Optional[int] = None  # <-- allow null in response
    class Config:
        from_attributes = True

class MarksResponse(Marks):
    student: Optional["StudentResponse"] = None
    teacher: Optional["TeacherResponse"] = None
    subject: Optional["SubjectResponse"] = None
    class Config:
        from_attributes = True




# ----------------- Fix forward references -----------------
StudentResponse.update_forward_refs()
TeacherResponse.update_forward_refs()
ClassResponse.update_forward_refs()
SubjectResponse.update_forward_refs()
AttendanceResponse.update_forward_refs()

