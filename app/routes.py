import io
from datetime import date

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    send_file,
    url_for,
)
from flask_login import current_user, login_required, login_user, logout_user

from .forms import CSVImportForm, LoginForm, StudentForm
from .models import Student, User, db
from .utils import export_students_to_csv, import_students_from_csv, paginate_query, per_page

main_bp = Blueprint("main", __name__)


@main_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.list_students"))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower()).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash("Logged in successfully.", "success")
            next_page = request.args.get("next") or url_for("main.list_students")
            return redirect(next_page)
        flash("Invalid credentials.", "danger")
    return render_template("login.html", form=form)


@main_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out.", "info")
    return redirect(url_for("main.login"))


@main_bp.route("/")
@login_required
def list_students():
    q = request.args.get("q", "").strip()
    status_filter = request.args.get("status", "").strip()
    page = request.args.get("page", 1, type=int)
    query = Student.query

    if q:
        like = f"%{q}%"
        query = query.filter(
            db.or_(Student.name.ilike(like), Student.email.ilike(like))
        )
    if status_filter:
        query = query.filter(Student.status == status_filter)

    pagination = paginate_query(query.order_by(Student.id.desc()), page, per_page())
    students = pagination.items
    import_form = CSVImportForm()

    return render_template(
        "students/list.html",
        students=students,
        pagination=pagination,
        q=q,
        status_filter=status_filter,
        import_form=import_form,
    )


@main_bp.route("/students/new", methods=["GET", "POST"])
@login_required
def create_student():
    form = StudentForm()
    if request.method == "GET":
        form.enrollment_date.data = date.today()

    if form.validate_on_submit():
        if Student.query.filter_by(email=form.email.data).first():
            flash("Email already exists.", "warning")
            return render_template("students/form.html", form=form, action="Create")

        student = Student(
            name=form.name.data,
            age=form.age.data,
            email=form.email.data,
            course=form.course.data,
            enrollment_date=form.enrollment_date.data,
            status=form.status.data,
        )
        db.session.add(student)
        db.session.commit()
        flash("Student created.", "success")
        return redirect(url_for("main.list_students"))
    return render_template("students/form.html", form=form, action="Create")


@main_bp.route("/students/<int:student_id>/edit", methods=["GET", "POST"])
@login_required
def edit_student(student_id: int):
    student = db.session.get(Student, student_id)
    if not student:
        flash("Student not found.", "danger")
        return redirect(url_for("main.list_students"))

    form = StudentForm(obj=student)
    if form.validate_on_submit():
        existing = Student.query.filter(
            Student.email == form.email.data, Student.id != student.id
        ).first()
        if existing:
            flash("Email already exists for another student.", "warning")
            return render_template("students/form.html", form=form, action="Edit")

        form.populate_obj(student)
        db.session.commit()
        flash("Student updated.", "success")
        return redirect(url_for("main.detail_student", student_id=student.id))
    return render_template("students/form.html", form=form, action="Edit")


@main_bp.route("/students/<int:student_id>/delete", methods=["POST"])
@login_required
def delete_student(student_id: int):
    student = db.session.get(Student, student_id)
    if not student:
        flash("Student not found.", "danger")
        return redirect(url_for("main.list_students"))
    db.session.delete(student)
    db.session.commit()
    flash("Student deleted.", "info")
    return redirect(url_for("main.list_students"))


@main_bp.route("/students/<int:student_id>")
@login_required
def detail_student(student_id: int):
    student = db.session.get(Student, student_id)
    if not student:
        flash("Student not found.", "danger")
        return redirect(url_for("main.list_students"))
    return render_template("students/detail.html", student=student)


@main_bp.route("/students/export")
@login_required
def export_students():
    q = request.args.get("q", "").strip()
    status_filter = request.args.get("status", "").strip()
    query = Student.query
    if q:
        like = f"%{q}%"
        query = query.filter(
            db.or_(Student.name.ilike(like), Student.email.ilike(like))
        )
    if status_filter:
        query = query.filter(Student.status == status_filter)
    students = query.order_by(Student.id.desc()).all()
    csv_content = export_students_to_csv(students)
    buffer = io.BytesIO(csv_content.encode("utf-8"))
    return send_file(
        buffer,
        as_attachment=True,
        download_name="students.csv",
        mimetype="text/csv",
    )


@main_bp.route("/students/import", methods=["POST"])
@login_required
def import_students():
    form = CSVImportForm()
    if form.validate_on_submit():
        file = form.file.data
        imported, errors = import_students_from_csv(file)
        if imported:
            flash(f"Imported/updated {imported} students.", "success")
        for err in errors:
            flash(err, "danger")
    else:
        flash("Please upload a valid CSV file.", "warning")
    return redirect(url_for("main.list_students"))

