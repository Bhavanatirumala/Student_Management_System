from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField, FileRequired
from wtforms import DateField, IntegerField, PasswordField, SelectField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, Length, NumberRange

STATUS_CHOICES = [
    ("active", "Active"),
    ("graduated", "Graduated"),
    ("suspended", "Suspended"),
    ("inactive", "Inactive"),
]


class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")


class StudentForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=120)])
    age = IntegerField("Age", validators=[DataRequired(), NumberRange(min=1, max=120)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    course = StringField("Course", validators=[DataRequired(), Length(max=120)])
    enrollment_date = DateField("Enrollment Date", validators=[DataRequired()])
    status = SelectField("Status", choices=STATUS_CHOICES, validators=[DataRequired()])
    submit = SubmitField("Save")


class CSVImportForm(FlaskForm):
    file = FileField(
        "CSV File",
        validators=[
            FileRequired(),
            FileAllowed(["csv"], "CSV files only."),
        ],
    )
    submit = SubmitField("Import CSV")



