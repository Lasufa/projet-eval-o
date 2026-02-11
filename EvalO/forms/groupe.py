from flask_wtf import FlaskForm
from wtforms import StringField, SelectField
from wtforms.validators import DataRequired
from EvalO.model import Groupe

class ChoisirGroupeForm(FlaskForm):
    def __init__(self, num_evaluation, groupe_a_retirer , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_groupe.choices = Groupe.liste_groupe_ameliore(num_evaluation, groupe_a_retirer)

    combo_box_groupe = SelectField('Groupe associé associée' ,validators=[DataRequired()], coerce=int)

    def get_combo_box_groupe(self):
        return self.combo_box_groupe.data

class RejoindreUnGroupeForm(FlaskForm):
    def __init__(self, num_evaluation, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.nom_groupe.choices = Groupe.liste_groupe(num_evaluation)
    nom_groupe = SelectField('Nom de groupe', validators=[DataRequired()], coerce=int)

    def get_nom_groupe(self):
        return self.nom_groupe.data

class FormerGroupeForm(FlaskForm):
    nom_groupe = StringField('Nom du groupe', validators=[DataRequired()])

    def get_nom_groupe(self):
        return self.nom_groupe.data