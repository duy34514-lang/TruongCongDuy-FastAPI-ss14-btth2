from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas import StudentCreate, StudentUpdate
from services import (
    get_students,
    get_student_by_id,
    create_student,
    update_student,
    delete_student
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("")
def get_all_students(
    db: Session = Depends(get_db)
):
    return get_students(db)


@router.get("/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return get_student_by_id(db, student_id)


@router.post("")
def add_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return create_student(db, student)


@router.put("/{student_id}")
def edit_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)
):
    return update_student(
        db,
        student_id,
        student
    )


@router.delete("/{student_id}")
def remove_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return delete_student(
        db,
        student_id
    )
