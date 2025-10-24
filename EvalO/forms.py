from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired


class FormLienGit(FlaskForm):
    lien_git=StringField("Lien Github", validators=[DataRequired()])