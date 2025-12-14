from app.models import Student, db


def login(client, email="admin@test.com", password="password"):
    return client.post(
        "/login", data={"email": email, "password": password}, follow_redirects=True
    )


def test_login_logout_flow(client):
    resp = login(client)
    assert resp.status_code == 200
    assert b"Logged in successfully" in resp.data

    resp = client.get("/logout", follow_redirects=True)
    assert b"Logged out." in resp.data


def test_create_student_route(client, test_app):
    login(client)
    with test_app.app_context():
        before = Student.query.count()
    resp = client.post(
        "/students/new",
        data={
            "name": "Route Student",
            "age": 19,
            "email": "route@example.com",
            "course": "History",
            "enrollment_date": "2024-01-01",
            "status": "active",
        },
        follow_redirects=True,
    )
    assert resp.status_code == 200
    assert b"Student created." in resp.data
    with test_app.app_context():
        after = Student.query.count()
    assert after == before + 1


def test_list_requires_login(client):
    resp = client.get("/")
    assert resp.status_code == 302
    assert "/login" in resp.location

