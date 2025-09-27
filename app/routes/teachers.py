from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import crud, schemas, auth, models
from app.database import get_db

router = APIRouter(prefix="/teachers", tags=["Teachers"])


# ---------------- Create Teacher (Admin only) ----------------
@router.post("/", response_model=schemas.Teacher, status_code=status.HTTP_201_CREATED)
def add_teacher(
    teacher: schemas.TeacherCreate,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.admin_required),  # get the logged-in admin
):
    return crud.create_teacher(db, teacher, user_id=current_user.id)


# ---------------- Get All Teachers (Admin only) ----------------
@router.get("/", response_model=list[schemas.Teacher])
def list_teachers(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required),
):
    return crud.get_teachers(db, skip=skip, limit=limit)


# ---------------- Get Single Teacher (Admin OR Teacher themselves) ----------------
@router.get("/{teacher_id}", response_model=schemas.Teacher)
def get_teacher(
    teacher_id: int,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.get_current_user),
):
    db_teacher = crud.get_teacher(db, teacher_id)
    if not db_teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")

    # Admin can view any teacher
    if current_user.role.value == "admin":
        return db_teacher

    # Teacher can only view their own record
    teacher = db.query(models.Teacher).filter(models.Teacher.user_id == current_user.id).first()
    if current_user.role.value == "teacher" and teacher and db_teacher.id == teacher.id:
        return db_teacher

    raise HTTPException(status_code=403, detail="Not authorized to view this teacher")


# ---------------- Update Teacher (Admin OR Teacher themselves) ----------------
@router.put("/{teacher_id}", response_model=schemas.Teacher)
def update_teacher(
    teacher_id: int,
    teacher: schemas.TeacherUpdate,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.get_current_user),
):
    # Admin can update any teacher
    if current_user.role.value == "admin":
        return crud.update_teacher(db, teacher_id, teacher)

    # Teacher can update only themselves
    teacher_record = db.query(models.Teacher).filter(models.Teacher.user_id == current_user.id).first()
    if current_user.role.value == "teacher" and teacher_record and teacher_record.id == teacher_id:
        return crud.update_teacher(db, teacher_id, teacher)

    raise HTTPException(status_code=403, detail="Not authorized to update this teacher")

# ---------------- Delete Teacher (Admin only) ----------------
@router.delete("/{teacher_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_teacher(
    teacher_id: int,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required),
):
    success = crud.delete_teacher(db, teacher_id)
    if not success:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return {"message": "Teacher deleted successfully"}
