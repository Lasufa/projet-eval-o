from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, TextAreaField
from wtforms.validators import DataRequired


class FormLienGit(FlaskForm):
    lien_git=StringField("Lien Github", validators=[DataRequired()])



class AutoEvalForm(FlaskForm):
    note = FloatField('Predire la note', validators=[DataRequired()])


class FeedbackForm(FlaskForm):
    feedback = TextAreaField('Votre feedback', validators=[DataRequired()],
                             render_kw={"class": "form-control", "rows": 6, "placeholder": "Écrivez votre feedback..."})

class RejoindreUnGroupeForm(FlaskForm):
    nom_groupe = StringField('Nom de groupe', validators=[DataRequired()])