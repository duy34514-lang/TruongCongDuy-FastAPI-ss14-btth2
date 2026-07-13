from sqlalchemy.orm import Session

from models import Student
from response import success_response, error_response
from schemas import StudentCreate, StudentUpdate


def get_students(db: Session):
    students = db.query(Student).all()

    return success_response(
        200,
        "Lấy danh sách sinh viên thành công",
        students
    )


def get_student_by_id(db: Session, student_id: int):
    student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )

    if student is None:
        error_response(
            404,
            "Không tìm thấy sinh viên"
        )

    return success_response(
        200,
        "Lấy thông tin sinh viên thành công",
        student
    )


def create_student(db: Session, new_student: StudentCreate):
    check_email = (
        db.query(Student)
        .filter(Student.email == new_student.email)
        .first()
    )

    if check_email:
        error_response(
            400,
            "Email đã tồn tại"
        )

    student = Student(
        full_name=new_student.full_name,
        email=new_student.email,
        major=new_student.major,
        gpa=new_student.gpa
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return success_response(
        201,
        "Thêm sinh viên thành công",
        student
    )


def update_student(
    db: Session,
    student_id: int,
    update_student: StudentUpdate
):
    student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )

    if student is None:
        error_response(
            404,
            "Không tìm thấy sinh viên"
        )

    check_email = (
        db.query(Student)
        .filter(
            Student.email == update_student.email,
            Student.id != student_id
        )
        .first()
    )

    if check_email:
        error_response(
            400,
            "Email đã tồn tại"
        )

    student.full_name = update_student.full_name
    student.email = update_student.email
    student.major = update_student.major
    student.gpa = update_student.gpa

    db.commit()
    db.refresh(student)

    return success_response(
        200,
        "Cập nhật sinh viên thành công",
        student
    )


def delete_student(
    db: Session,
    student_id: int
):
    student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )

    if student is None:
        error_response(
            404,
            "Không tìm thấy sinh viên"
        )

    db.delete(student)
    db.commit()

    return success_response(
        200,
        "Xóa sinh viên thành công",
        student
    )
