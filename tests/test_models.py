from app.models import Student, User, db


def test_user_password_hashing(test_app):
    with test_app.app_context():
        user = User(email="hash@test.com")
        user.set_password("secret")
        db.session.add(user)
        db.session.commit()
        assert user.check_password("secret")
        assert not user.check_password("wrong")


def test_student_creation(test_app):
    with test_app.app_context():
        student = Student(
            name="Jane Doe",
            age=21,
            email="jane@example.com",
            course="Math",
            status="active",
        )
        db.session.add(student)
        db.session.commit()
        saved = Student.query.filter_by(email="jane@example.com").first()
        assert saved is not None
        assert saved.name == "Jane Doe"



