from flask_wtf import FlaskForm
from wtforms import StringField, HiddenField, FloatField
from wtforms.validators import DataRequired
from wtforms import PasswordField


class Auto_eval_form(FlaskForm):
    note = FloatField('Predire la note', validators=[DataRequired()])