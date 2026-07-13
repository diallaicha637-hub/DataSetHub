from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed, FileRequired

from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    TextAreaField
)

from wtforms.validators import (
    DataRequired,
    Email,
    EqualTo,
    Length
)


class RegisterForm(FlaskForm):

    username = StringField(
        "Nom d'utilisateur",
        validators=[DataRequired(), Length(min=3, max=100)]
    )

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()]
    )

    password = PasswordField(
        "Mot de passe",
        validators=[DataRequired(), Length(min=6)]
    )

    confirm_password = PasswordField(
        "Confirmer le mot de passe",
        validators=[
            DataRequired(),
            EqualTo("password")
        ]
    )

    submit = SubmitField("S'inscrire")


class LoginForm(FlaskForm):

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()]
    )

    password = PasswordField(
        "Mot de passe",
        validators=[DataRequired()]
    )

    submit = SubmitField("Connexion")


class DatasetForm(FlaskForm):

    name = StringField(
        "Nom du Dataset",
        validators=[DataRequired()]
    )

    description = TextAreaField(
        "Description",
        validators=[DataRequired()]
    )

    file = FileField(
        "Fichier CSV",
        validators=[
            FileRequired(),
            FileAllowed(["csv"], "Seuls les fichiers CSV sont autorisés.")
        ]
    )

    submit = SubmitField("Ajouter")