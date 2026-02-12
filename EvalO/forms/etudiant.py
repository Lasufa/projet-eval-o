from flask_wtf import FlaskForm
from wtforms import SelectField, StringField, FloatField
from wtforms.validators import DataRequired, InputRequired, NumberRange
from EvalO.model import Etudiant

class FormLienGit(FlaskForm):
    def __init__(self, num_evaluation, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.num_evaluation = num_evaluation
    lien_git=StringField("Lien Github", validators=[DataRequired()])

    def get_lien_git(self):
        return self.lien_git.data

class AutoEvalForm(FlaskForm):
    note = FloatField('Predire la note', validators=[InputRequired(), NumberRange(min=0, max=20)])
    
    def get_note(self):
        return self.note.data

class ChoisirEtudiantForm(FlaskForm):
    def __init__(self, promo_cible, etudiants_a_retirer , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_etudiant.choices = Etudiant.liste_etudiant(promo_cible, etudiants_a_retirer)

    combo_box_etudiant = SelectField('Etudiant associée' ,validators=[DataRequired()], coerce=int)

    def get_combo_box_etudiant(self):
        return self.combo_box_etudiant.data