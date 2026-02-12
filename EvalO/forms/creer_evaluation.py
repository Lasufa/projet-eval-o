from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, SelectField
from wtforms.validators import DataRequired
from EvalO.model import Ressource

class CreerEvaluationForm(FlaskForm):

    def __init__(self, promo_cible, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_ressource.choices = Ressource.liste_ressource(promo_cible)

    nom_evaluation = StringField('Nom de l\'évaluation', validators=[DataRequired()])
    combo_box_ressource = SelectField('Ressource associée' ,validators=[DataRequired()])
    coef_evaluation = FloatField('Coefficient de l\'évaluation', validators=[DataRequired()])

    def get_combo_box_ressource(self):
        return self.combo_box_ressource.data
    
    def get_nom_evaluation(self):
        return self.nom_evaluation.data
    
    def get_coef_evaluation(self):
        return self.coef_evaluation.data