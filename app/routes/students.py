
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas, auth, models
from app.database import get_db

router = APIRouter(prefix="/students", tags=["Students"])

# Create student (Teacher or Admin only)
@router.post(
    "/",
    response_model=schemas.StudentResponse,
    dependencies=[Depends(auth.teacher_or_admin_required)]
)
def create_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)  # <-- get the logged-in user
):
    return crud.create_student(db, student, user_id=current_user.id)


# Get all students (Admin & Teacher can view)
@router.get("/", response_model=list[schemas.Student])
def list_students(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.get_current_user)
):
    if current_user.role.value in ["admin", "teacher"]:
        return crud.get_students(db, skip=skip, limit=limit)
    raise HTTPException(status_code=403, detail="Access forbidden")



# Get single student (Admin, Teacher & Student [own record])
@router.get("/{student_id}", response_model=schemas.Student)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.get_current_user),
):
    db_student = crud.get_student(db, student_id)
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Admin & Teacher can view any student
    if current_user.role.value in ["admin", "teacher"]:
        return db_student

    # Student can only view their own record
    student = db.query(models.Student).filter(models.Student.user_id == current_user.id).first()
    if current_user.role == "student" and student and db_student.id == student.id:
        return db_student

    raise HTTPException(status_code=403, detail="Access forbidden")


# Update student (Admin only)
@router.put("/{student_id}", response_model=schemas.Student)
def update_student(
    student_id: int,
    student: schemas.StudentUpdate,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required)
):
    db_student = crud.update_student(db, student_id, student)
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student


# Delete student (Admin only)
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required)
):
    success = crud.delete_student(db, student_id)
    if not success:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}
