from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas, auth
from app.database import get_db

router = APIRouter(prefix="/subjects", tags=["Subjects"])


# Create subject (Admin only)
@router.post("/", response_model=schemas.Subject)
def add_subject(
    subject: schemas.SubjectCreate,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required),
):
    return crud.create_subject(db, subject)


# Get all subjects (Admins, Teachers, Students can view)
@router.get("/", response_model=list[schemas.Subject])
def list_subjects(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.get_current_user),
):
    return crud.get_subjects(db, skip=skip, limit=limit)


# Get single subject (Admins, Teachers, Students can view)
@router.get("/{subject_id}", response_model=schemas.Subject)
def get_subject(
    subject_id: int,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.get_current_user),
):
    db_subject = crud.get_subject(db, subject_id)
    if not db_subject:
        raise HTTPException(status_code=404, detail="Subject not found")
    return db_subject


# Update subject (Admin only)
@router.put("/{subject_id}", response_model=schemas.Subject)
def update_subject(
    subject_id: int,
    subject: schemas.SubjectUpdate,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required),
):
    db_subject = crud.update_subject(db, subject_id, subject)
    if not db_subject:
        raise HTTPException(status_code=404, detail="Subject not found")
    return db_subject


# Delete subject (Admin only)
@router.delete("/{subject_id}")
def delete_subject(
    subject_id: int,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required),
):
    success = crud.delete_subject(db, subject_id)
    if not success:
        raise HTTPException(status_code=404, detail="Subject not found")
    return {"message": "Subject deleted successfully"}
