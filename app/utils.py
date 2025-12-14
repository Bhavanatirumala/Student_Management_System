import csv
import io
from typing import Iterable, List, Tuple

from flask import current_app

from .models import Student, db


def paginate_query(query, page: int, per_page: int):
    return query.paginate(page=page, per_page=per_page, error_out=False)


def export_students_to_csv(students: Iterable[Student]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["id", "name", "age", "email", "course", "enrollment_date", "status"])
    for student in students:
        writer.writerow(
            [
                student.id,
                student.name,
                student.age,
                student.email,
                student.course,
                student.enrollment_date.isoformat(),
                student.status,
            ]
        )
    return buffer.getvalue()


def import_students_from_csv(stream) -> Tuple[int, List[str]]:
    """
    Returns (imported_count, errors)
    """
    decoded = io.StringIO(stream.read().decode("utf-8"))
    reader = csv.DictReader(decoded)
    required_columns = {"name", "age", "email", "course", "enrollment_date", "status"}
    errors: List[str] = []
    imported = 0

    if not required_columns.issubset(set(reader.fieldnames or [])):
        return 0, ["CSV missing required columns."]

    for idx, row in enumerate(reader, start=2):  # header is line 1
        try:
            name = row["name"].strip()
            age = int(row["age"])
            email = row["email"].strip()
            course = row["course"].strip()
            enrollment_date = row["enrollment_date"]
            status = row.get("status", "active").strip() or "active"

            if not name or not email or not course:
                raise ValueError("name, email, and course are required")

            student = Student.query.filter_by(email=email).first()
            if student:
                student.name = name
                student.age = age
                student.course = course
                student.status = status
                student.enrollment_date = _parse_date(enrollment_date)
            else:
                student = Student(
                    name=name,
                    age=age,
                    email=email,
                    course=course,
                    status=status,
                    enrollment_date=_parse_date(enrollment_date),
                )
                db.session.add(student)
            imported += 1
        except Exception as exc:  # broad to surface CSV issues
            errors.append(f"Line {idx}: {exc}")

    if imported:
        db.session.commit()
    else:
        db.session.rollback()
    return imported, errors


def _parse_date(value: str):
    from datetime import datetime

    try:
        return datetime.fromisoformat(value).date()
    except ValueError:
        return datetime.strptime(value, "%Y-%m-%d").date()


def per_page() -> int:
    try:
        return int(current_app.config.get("PER_PAGE", 10))
    except Exception:
        return 10



