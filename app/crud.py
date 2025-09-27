from http.client import HTTPException
from sqlalchemy.orm import Session
from . import models, schemas

# ----------------- Students -----------------
def create_student(db: Session, student: schemas.StudentCreate, user_id: int):
    # Check if this user is already linked to a student
    existing_student = db.query(models.Student).filter(models.Student.user_id == user_id).first()
    if existing_student:
        raise HTTPException(status_code=400, detail="Student already linked to this user")

    # Create new student
    db_student = models.Student(
        user_id=user_id,
        name=student.name,
        age=student.age,
        roll_number=student.roll_number,
        class_id=student.class_id
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Student).offset(skip).limit(limit).all()

def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def update_student(db: Session, student_id: int, student: schemas.StudentUpdate):
    db_student = get_student(db, student_id)
    if db_student:
        for key, value in student.dict(exclude_unset=True).items():
            setattr(db_student, key, value)
        db.commit()
        db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int):
    db_student = get_student(db, student_id)
    if db_student:
        db.delete(db_student)
        db.commit()
        return True
    return False

# ----------------- Teachers -----------------
def create_teacher(db: Session, teacher: schemas.TeacherCreate, user_id: int):
    db_teacher = models.Teacher(**teacher.dict(), user_id=user_id)
    db.add(db_teacher)
    db.commit()
    db.refresh(db_teacher)
    return db_teacher

def get_teachers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Teacher).offset(skip).limit(limit).all()

def get_teacher(db: Session, teacher_id: int):
    return db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()

def update_teacher(db: Session, teacher_id: int, teacher: schemas.TeacherUpdate):
    db_teacher = get_teacher(db, teacher_id)
    if db_teacher:
        for key, value in teacher.dict(exclude_unset=True).items():
            setattr(db_teacher, key, value)
        db.commit()
        db.refresh(db_teacher)
    return db_teacher

def delete_teacher(db: Session, teacher_id: int):
    db_teacher = get_teacher(db, teacher_id)
    if db_teacher:
        db.delete(db_teacher)
        db.commit()
        return True
    return False

# ----------------- Classes -----------------
def create_class(db: Session, class_: schemas.ClassCreate):
    db_class = models.Class(**class_.dict())
    db.add(db_class)
    db.commit()
    db.refresh(db_class)
    return db_class

def get_classes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Class).offset(skip).limit(limit).all()

def get_class(db: Session, class_id: int):
    return db.query(models.Class).filter(models.Class.id == class_id).first()

def update_class(db: Session, class_id: int, class_: schemas.ClassUpdate):
    db_class = get_class(db, class_id)
    if db_class:
        for key, value in class_.dict(exclude_unset=True).items():
            setattr(db_class, key, value)
        db.commit()
        db.refresh(db_class)
    return db_class

def delete_class(db: Session, class_id: int):
    db_class = get_class(db, class_id)
    if db_class:
        db.delete(db_class)
        db.commit()
        return True
    return False

# ----------------- Subjects -----------------
def create_subject(db: Session, subject: schemas.SubjectCreate):
    db_subject = models.Subject(**subject.dict())
    db.add(db_subject)
    db.commit()
    db.refresh(db_subject)
    return db_subject

def get_subjects(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Subject).offset(skip).limit(limit).all()

def get_subject(db: Session, subject_id: int):
    return db.query(models.Subject).filter(models.Subject.id == subject_id).first()

def update_subject(db: Session, subject_id: int, subject: schemas.SubjectUpdate):
    db_subject = get_subject(db, subject_id)
    if db_subject:
        for key, value in subject.dict(exclude_unset=True).items():
            setattr(db_subject, key, value)
        db.commit()
        db.refresh(db_subject)
    return db_subject

def delete_subject(db: Session, subject_id: int):
    db_subject = get_subject(db, subject_id)
    if db_subject:
        db.delete(db_subject)
        db.commit()
        return True
    return False

# ----------------- Attendance -----------------
def create_attendance(db: Session, attendance: schemas.AttendanceCreate, teacher_id: int):
    data = attendance.dict()
    data['teacher_id'] = teacher_id  # overwrite whatever is in schema
    db_attendance = models.Attendance(**data)
    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)
    return db_attendance

def get_attendance(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Attendance).offset(skip).limit(limit).all()

def get_attendance_by_id(db: Session, attendance_id: int):
    return db.query(models.Attendance).filter(models.Attendance.id == attendance_id).first()

def update_attendance(db: Session, attendance_id: int, attendance: schemas.AttendanceUpdate):
    db_attendance = get_attendance_by_id(db, attendance_id)
    if db_attendance:
        for key, value in attendance.dict(exclude_unset=True).items():
            setattr(db_attendance, key, value)
        db.commit()
        db.refresh(db_attendance)
    return db_attendance

def delete_attendance(db: Session, attendance_id: int):
    db_attendance = get_attendance_by_id(db, attendance_id)
    if db_attendance:
        db.delete(db_attendance)
        db.commit()
        return True
    return False

# ----------------- Marks -----------------
def create_marks(db: Session, marks: schemas.MarksCreate, teacher_id: int):
    marks_data = marks.dict()
    marks_data.pop("teacher_id", None)  # remove if present
    db_marks = models.Marks(**marks_data, teacher_id=teacher_id)
    db.add(db_marks)
    db.commit()
    db.refresh(db_marks)
    return db_marks


def get_marks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Marks).offset(skip).limit(limit).all()

def update_marks(db: Session, marks_id: int, marks: schemas.MarksUpdate):
    db_marks = db.query(models.Marks).filter(models.Marks.id == marks_id).first()
    if db_marks:
        for key, value in marks.dict(exclude_unset=True).items():
            setattr(db_marks, key, value)
        db.commit()
        db.refresh(db_marks)
    return db_marks

def delete_marks(db: Session, marks_id: int):
    db_marks = db.query(models.Marks).filter(models.Marks.id == marks_id).first()
    if db_marks:
        db.delete(db_marks)
        db.commit()
        return True
    return False

