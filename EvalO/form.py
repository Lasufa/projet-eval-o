from flask_wtf import FlaskForm
from wtforms import StringField, HiddenField, FloatField, TextAreaField
from wtforms.validators import DataRequired
from wtforms import PasswordField


class Auto_eval_form(FlaskForm):
    note = FloatField('Predire la note', validators=[DataRequired()])


class Feedback_form(FlaskForm):
    feedback = TextAreaField('Votre feedback', validators=[DataRequired()],
                             render_kw={"class": "form-control", "rows": 6, "placeholder": "Écrivez votre feedback..."})