from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, TextAreaField, SelectField, RadioField
from wtforms.validators import DataRequired
from EvalO.model import Ressource, Apprentissage, Competence

class CreerSaeForm(FlaskForm):

    def __init__(self, promo_cible, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_ressource.choices = Ressource.liste_ressource_sae(promo_cible)

    nom_sae = StringField('Nom de la SAE', validators=[DataRequired()])
    combo_box_ressource = SelectField('Ressource associée' ,validators=[DataRequired()])
    coef_sae = FloatField('Coefficient de la SAE', validators=[DataRequired()])
    checkbox_demander_git = RadioField('Demander un dépôt Git ?', choices=[('O','Oui'), ('N','Non')], validators=[DataRequired()])

    # nombre_max_eleves_par_groupe = IntegerField('Nombre maximum d\'élèves par groupe :')

    description = TextAreaField('Description/Consignes de la SAE', validators=[DataRequired()])

class CreerACSForm(FlaskForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_competences.choices = Competence.liste_competences()

    nom_acs = StringField('Nom de l\'ACS (Exemple : "AC1.01")', validators=[DataRequired()])
    combo_box_competences = SelectField('Compétence associée' ,validators=[DataRequired()])
    description_acs = TextAreaField('Description de l\'ACS', validators=[DataRequired()])

class AjouterCritereForm(FlaskForm):
    def __init__(self, engroupe=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_competences.choices = Competence.liste_competences()
        self.acs_associe.choices = []
        if engroupe:
            self.mode_eval.choices = [('individuel','individuel'), ('groupe','groupe'), ('mixte','mixte')]
        else:
            self.mode_eval.choices = [('individuel', 'individuel')]
    
    combo_box_competences = SelectField('Compétence associée', validators=[DataRequired()])
    nom_critere = StringField('Nom du critère', validators=[DataRequired()])
    nbr_points_critere = FloatField('Nombre de points du critère', validators=[DataRequired()])
    acs_associe = SelectField('ACS associé', validators=[DataRequired()], validate_choice=False)
    mode_eval = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])

class AjouterLivrableForm(FlaskForm):

    def __init__(self, engroupe=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if engroupe:
            self.mode_eval.choices = [('individuel','individuel'), ('groupe','groupe'), ('mixte','mixte')]
        else:
            self.mode_eval.choices = [('individuel')]

    nom_livrable = StringField('Nom du livrable', validators=[DataRequired()])
    nbr_points_livrable = FloatField('Nombre de points du livrable', validators=[DataRequired()])
    mode_eval = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])

class AjouterBonusForm(FlaskForm):

    def __init__(self, engroupe=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if engroupe:
            self.mode_eval.choices = [('individuel','individuel'), ('groupe','groupe'), ('mixte','mixte')]
        else:
            self.mode_eval.choices = [('individuel')]


    nom_bonus = StringField('Nom du bonus', validators=[DataRequired()])
    nbr_points_bonus = FloatField('Nombre de points du bonus', validators=[DataRequired()])
    mode_eval = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])