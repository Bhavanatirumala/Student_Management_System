import os
import tempfile

import pytest

from app import create_app, db
from app.models import User


@pytest.fixture()
def test_app():
    db_fd, db_path = tempfile.mkstemp()
    os.environ["DATABASE_URL"] = f"sqlite:///{db_path}"
    os.environ["WTF_CSRF_ENABLED"] = "False"
    app = create_app()
    app.config.update(
        TESTING=True,
        WTF_CSRF_ENABLED=False,
        SECRET_KEY="test-key",
    )
    with app.app_context():
        db.create_all()
        admin = User(email="admin@test.com")
        admin.set_password("password")
        db.session.add(admin)
        db.session.commit()

    yield app

    os.close(db_fd)
    os.unlink(db_path)


@pytest.fixture()
def client(test_app):
    return test_app.test_client()


@pytest.fixture()
def runner(test_app):
    return test_app.test_cli_runner()



