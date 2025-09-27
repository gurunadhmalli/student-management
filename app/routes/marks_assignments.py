from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas, auth
from app.database import get_db

router = APIRouter(prefix="/marks_assignments", tags=["Marks & Assignments"])


# ---------------- MARKS ---------------- #

# Create marks (Teacher/Admin)
@router.post("/marks", response_model=schemas.Marks)
def add_marks(
    marks: schemas.MarksCreate,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.teacher_or_admin_required),
):
    teacher_id = None
    if current_user.role == "teacher":
        # Get teacher record linked to current user
        teacher = db.query(crud.models.Teacher).filter(crud.models.Teacher.user_id == current_user.id).first()
        if not teacher:
            raise HTTPException(status_code=404, detail="Teacher profile not found")
        teacher_id = teacher.id
    return crud.create_marks(db, marks, teacher_id=teacher_id)


# List marks
@router.get("/marks", response_model=list[schemas.Marks])
def list_marks(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.get_current_user),
):
    # Ensure role is a string (works if using Enum)
    role = getattr(current_user.role, "value", current_user.role)

    if role == "admin":
        return crud.get_marks(db, skip=skip, limit=limit)

    elif role == "teacher":
        teacher = db.query(crud.models.Teacher).filter(crud.models.Teacher.user_id == current_user.id).first()
        if not teacher:
            raise HTTPException(status_code=404, detail="Teacher profile not found")
        return db.query(crud.models.Marks).filter(crud.models.Marks.teacher_id == teacher.id).offset(skip).limit(limit).all()

    elif role == "student":
        student = db.query(crud.models.Student).filter(crud.models.Student.user_id == current_user.id).first()
        if not student:
            raise HTTPException(status_code=404, detail="Student profile not found")
        return db.query(crud.models.Marks).filter(crud.models.Marks.student_id == student.id).offset(skip).limit(limit).all()

    else:
        raise HTTPException(status_code=403, detail="Not authorized")


# Update marks (Teacher/Admin)
@router.put("/marks/{marks_id}", response_model=schemas.Marks)
def update_marks(
    marks_id: int,
    marks: schemas.MarksUpdate,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.teacher_or_admin_required),
):
    db_marks = crud.update_marks(db, marks_id, marks)
    if not db_marks:
        raise HTTPException(status_code=404, detail="Marks not found")
    # Optional: enforce teacher ownership
    if current_user.role == "teacher":
        teacher = db.query(crud.models.Teacher).filter(crud.models.Teacher.user_id == current_user.id).first()
        if db_marks.teacher_id != teacher.id:
            raise HTTPException(status_code=403, detail="Cannot edit marks of other teachers")
    return db_marks


# Delete marks (Admin only)
@router.delete("/marks/{marks_id}")
def delete_marks(
    marks_id: int,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required),
):
    success = crud.delete_marks(db, marks_id)
    if not success:
        raise HTTPException(status_code=404, detail="Marks not found")
    return {"message": "Marks deleted successfully"}
