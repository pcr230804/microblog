import sqlalchemy as sa
from flask_babel import _
from flask_babel import lazy_gettext as _l
from flask_wtf import FlaskForm
from wtforms import BooleanField, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError

from app import db
from app.models import User


class LoginForm(FlaskForm):
    username = StringField(_l("Username"), validators=[DataRequired()])  # type: ignore[assignment]
    password = PasswordField(_l("Password"), validators=[DataRequired()])  # type: ignore[assignment]
    remember_me = BooleanField(_l("Remember Me"))  # type: ignore[assignment]
    submit = SubmitField(_l("Sign In"))  # type: ignore[assignment]


class RegistrationForm(FlaskForm):
    username = StringField(_l("Username"), validators=[DataRequired()])  # type: ignore[assignment]
    email = StringField(_l("Email"), validators=[DataRequired(), Email()])  # type: ignore[assignment]
    password = PasswordField(_l("Password"), validators=[DataRequired()])  # type: ignore[assignment]
    password2 = PasswordField(
        _l("Repeat Password"),  # type: ignore[assignment]
        validators=[
            DataRequired(),
            EqualTo("password"),
        ],
    )
    submit = SubmitField(_l("Register"))  # type: ignore[assignment]

    def validate_username(self, username):
        user = db.session.scalar(sa.select(User).where(User.username == username.data))
        if user is not None:
            raise ValidationError(_("Please use a different username."))

    def validate_email(self, email):
        user = db.session.scalar(sa.select(User).where(User.email == email.data))
        if user is not None:
            raise ValidationError(_("Please use a different email address."))


class ResetPasswordRequestForm(FlaskForm):
    email = StringField(_l("Email"), validators=[DataRequired(), Email()])  # type: ignore[assignment]
    submit = SubmitField(_l("Request Password Reset"))  # type: ignore[assignment]


class ResetPasswordForm(FlaskForm):
    password = PasswordField(_l("Password"), validators=[DataRequired()])  # type: ignore[assignment]
    password2 = PasswordField(
        _l("Repeat Password"),  # type: ignore[assignment]
        validators=[
            DataRequired(),
            EqualTo("password"),
        ],
    )
    submit = SubmitField(_l("Request Password Reset"))  # type: ignore[assignment]
