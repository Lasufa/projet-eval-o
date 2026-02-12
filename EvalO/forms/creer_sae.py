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

    def get_nom_sae(self):
        return self.nom_sae.data
    
    def get_combo_box_ressource(self):
        return self.combo_box_ressource.data
    
    def get_coef_sae(self):
        return self.coef_sae.data
    
    def get_checkbox_demander_git(self):
        return self.checkbox_demander_git.data
    
    def get_description(self):
        return self.description.data
    
class CreerACSForm(FlaskForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_competences.choices = Competence.liste_competences()

    nom_acs = StringField('Nom de l\'ACS (Exemple : "AC1.01")', validators=[DataRequired()])
    combo_box_competences = SelectField('Compétence associée' ,validators=[DataRequired()])
    description_acs = TextAreaField('Description de l\'ACS', validators=[DataRequired()])

    def get_nom_acs(self):
        return self.nom_acs.data
    
    def get_combo_box_competences(self):
        return self.combo_box_competences.data
    
    def get_description_acs(self):
        return self.description_acs.data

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

    def get_nom_critere(self):
        return self.nom_critere.data
    
    def get_nbr_points_critere(self):
        return self.nbr_points_critere.data
    
    def get_acs_associe(self):
        return self.acs_associe.data
    
    def get_mode_eval(self):
        return self.mode_eval.data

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

    def get_nom_livrable(self):
        return self.nom_livrable.data
    
    def get_nbr_points_livrable(self):
        return self.nbr_points_livrable.data

    def get_mode_eval(self):
        return self.mode_eval.data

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

    def get_nom_bonus(self):
        return self.nom_bonus.data
    
    def get_nbr_points_bonus(self):
        return self.nbr_points_bonus.data
    
    def get_mode_eval(self):
        return self.mode_eval.data