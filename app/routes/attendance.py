from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas, auth, models
from app.database import get_db

router = APIRouter(prefix="/attendance", tags=["Attendance"])


# ---------------- Attendance Routes ---------------- #

# Create attendance record (Admin & Teacher)
@router.post("/", response_model=schemas.Attendance)
def add_attendance(
    attendance: schemas.AttendanceCreate,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.require_role(["admin", "teacher"]))
):
    teacher_id = attendance.teacher_id  # default from request

    if current_user.role == "teacher":
        teacher = db.query(models.Teacher).filter(models.Teacher.user_id == current_user.id).first()
        if not teacher:
            raise HTTPException(status_code=404, detail="Teacher profile not found")
        teacher_id = teacher.id  # override with logged-in teacher

    if not teacher_id:
        raise HTTPException(status_code=400, detail="Teacher ID must be provided")

    return crud.create_attendance(db, attendance, teacher_id=teacher_id)


# List all attendance records (Admin & Teacher)
@router.get("/", response_model=List[schemas.Attendance])
def list_attendance(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.require_role(["admin", "teacher"]))
):
    # Admin sees all attendance
    if current_user.role.value == "admin":
        attendances = crud.get_attendance(db, skip=skip, limit=limit)
    # Teacher sees only their own attendance
    elif current_user.role.value == "teacher":
        teacher = db.query(models.Teacher).filter(models.Teacher.user_id == current_user.id).first()
        if not teacher:
            raise HTTPException(status_code=404, detail="Teacher profile not found")
        attendances = (
            db.query(models.Attendance)
            .filter(models.Attendance.teacher_id == teacher.id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    else:
        raise HTTPException(status_code=403, detail="Not authorized to view attendance")

    # Ensure a list is always returned
    return attendances or []

# Get a single attendance record (Admin, Teacher, Student - own record)
@router.get("/{attendance_id}", response_model=schemas.Attendance)
def get_attendance(attendance_id: int, db: Session = Depends(get_db),
                   current_user: schemas.User = Depends(auth.require_role(["admin", "teacher"]))):
    
    attendance = crud.get_attendance_by_id(db, attendance_id)
    
    if not attendance:
        # Must raise 404 if the record does not exist
        raise HTTPException(status_code=404, detail="Attendance not found")
    
    if current_user.role == "admin":
        return attendance
    
    if current_user.role == "teacher":
        teacher = db.query(models.Teacher).filter(models.Teacher.user_id == current_user.id).first()
        if not teacher:
            raise HTTPException(status_code=404, detail="Teacher profile not found")
        
        # Check teacher owns this attendance
        if attendance.teacher_id != teacher.id:
            raise HTTPException(status_code=403, detail="Not authorized")
    
    return attendance

# Update attendance (Admin & Teacher)
@router.put("/{attendance_id}", response_model=schemas.Attendance)
def update_attendance(
    attendance_id: int,
    attendance: schemas.AttendanceUpdate,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.require_role(["admin", "teacher"]))
):
    db_attendance = crud.update_attendance(db, attendance_id, attendance)
    if not db_attendance:
        raise HTTPException(status_code=404, detail="Attendance record not found")

    # Teacher can only update their own attendance records
    if current_user.role == "teacher":
        teacher = db.query(models.Teacher).filter(models.Teacher.user_id == current_user.id).first()
        if db_attendance.teacher_id != teacher.id:
            raise HTTPException(status_code=403, detail="Cannot edit attendance of other teachers")

    return db_attendance


# Delete attendance (Admin only)
@router.delete("/{attendance_id}")
def delete_attendance(
    attendance_id: int,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required)
):
    success = crud.delete_attendance(db, attendance_id)
    if not success:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return {"message": "Attendance record deleted successfully"}
