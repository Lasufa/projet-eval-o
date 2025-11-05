from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, TextAreaField, SelectField
from wtforms.validators import DataRequired
from EvalO.tools import liste_ressource

class FormLienGit(FlaskForm):
    lien_git=StringField("Lien Github", validators=[DataRequired()])



class AutoEvalForm(FlaskForm):
    note = FloatField('Predire la note', validators=[DataRequired()])


class FeedbackForm(FlaskForm):
    feedback = TextAreaField('Votre feedback', validators=[DataRequired()],
                             render_kw={"class": "form-control", "rows": 6, "placeholder": "Écrivez votre feedback..."})
    

class CreerEvaluationForm(FlaskForm):

    def __init__(self, promo_cible=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_ressource.choices = liste_ressource(promo_cible)

    nom_evaluation = StringField('Nom de l\'évaluation', validators=[DataRequired()])
    combo_box_ressource = SelectField('Ressource associée' ,validators=[DataRequired()])
    coef_evaluation = FloatField('Coefficient de l\'évaluation', validators=[DataRequired()])

class RejoindreUnGroupeForm(FlaskForm):
    nom_groupe = StringField('Nom de groupe', validators=[DataRequired()])