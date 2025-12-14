import os
import sys
import random
from datetime import date, timedelta
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app import create_app
from app.models import Student, User, db


def seed_admin(email: str, password: str) -> User:
    user = User.query.filter_by(email=email).first()
    if not user:
        user = User(email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
    return user


def seed_students(count: int = 15) -> None:
    courses = ["Mathematics", "Physics", "Chemistry", "Biology", "History", "CS"]
    statuses = ["active", "graduated", "suspended", "inactive"]
    if Student.query.count() >= count:
        return
    for idx in range(count):
        student = Student(
            name=f"Student {idx+1}",
            age=random.randint(18, 30),
            email=f"student{idx+1}@example.com",
            course=random.choice(courses),
            enrollment_date=date.today() - timedelta(days=random.randint(10, 500)),
            status=random.choice(statuses),
        )
        db.session.add(student)
    db.session.commit()


def main() -> None:
    app = create_app()
    with app.app_context():
        db.create_all()
        admin_email = os.getenv("ADMIN_EMAIL", "admin@example.com")
        admin_password = os.getenv("ADMIN_PASSWORD", "admin123")
        seed_admin(admin_email, admin_password)
        seed_students()
        print("Seed completed.")
        print(f"Admin login -> email: {admin_email}, password: {admin_password}")


if __name__ == "__main__":
    main()



