from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas, auth
from app.database import get_db

router = APIRouter(prefix="/classes", tags=["Classes"])


# Create class (Admin only)
@router.post("/", response_model=schemas.Class)
def add_class(
    cls: schemas.ClassCreate,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required),
):
    return crud.create_class(db, cls)


# Get all classes (Admins, Teachers, Students can view)
@router.get("/", response_model=list[schemas.Class])
def list_classes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.get_current_user),
):
    return crud.get_classes(db, skip=skip, limit=limit)


# Get single class (Admins, Teachers, Students can view)
@router.get("/{class_id}", response_model=schemas.Class)
def get_class(
    class_id: int,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(auth.get_current_user),
):
    db_class = crud.get_class(db, class_id)
    if not db_class:
        raise HTTPException(status_code=404, detail="Class not found")
    return db_class


# Update class (Admin only)
@router.put("/{class_id}", response_model=schemas.Class)
def update_class(
    class_id: int,
    cls: schemas.ClassUpdate,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required),
):
    db_class = crud.update_class(db, class_id, cls)
    if not db_class:
        raise HTTPException(status_code=404, detail="Class not found")
    return db_class


# Delete class (Admin only)
@router.delete("/{class_id}")
def delete_class(
    class_id: int,
    db: Session = Depends(get_db),
    _: schemas.User = Depends(auth.admin_required),
):
    success = crud.delete_class(db, class_id)
    if not success:
        raise HTTPException(status_code=404, detail="Class not found")
    return {"message": "Class deleted successfully"}
