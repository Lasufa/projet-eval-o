from flask_wtf import FlaskForm
from wtforms import FloatField, SelectField, TextAreaField
from wtforms.validators import DataRequired, InputRequired, NumberRange
from EvalO.model import Etudiant, Groupe

class NoterGroupeForm(FlaskForm):
    def __init__(self, num_evaluation, groupe_a_retirer , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_groupe.choices = Groupe.liste_groupe_ameliore(num_evaluation, groupe_a_retirer)

    combo_box_groupe = SelectField('Groupe associé associée' ,validators=[DataRequired()], coerce=int)
    note = FloatField('Note', validators=[InputRequired(), NumberRange(min=0, max=20)])

    def get_combo_box_groupe(self):
        return self.combo_box_groupe.data
    
    def get_note(self):
        return self.note.data

class NoterEtudiantForm(FlaskForm):
    def __init__(self, promo_cible, etudiants_a_retirer , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_etudiant.choices = Etudiant.liste_etudiant(promo_cible, etudiants_a_retirer)

    combo_box_etudiant = SelectField('Etudiant associée' ,validators=[DataRequired()], coerce=int)
    note = FloatField('Note', validators=[InputRequired(), NumberRange(min=0, max=20)])

    def get_combo_box_etudiant(self):
        return self.combo_box_etudiant.data
    
    def get_note(self):
        return self.note.data

class FeedbackForm(FlaskForm):

    def __init__(self, registered_feedback=None, *args, **kwargs):
        super().__init__(*args, **kwargs)  
        if registered_feedback and not self.is_submitted():
            self.feedback.data = registered_feedback
        
    feedback = TextAreaField('Votre feedback', validators=[DataRequired()],
                             render_kw={"class": "form-control", "rows": 6, "placeholder": "Écrivez votre feedback..."})
    
    
    def get_feedback(self):
        return self.feedback.data