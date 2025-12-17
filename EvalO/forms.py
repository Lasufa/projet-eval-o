from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, TextAreaField, SelectField, BooleanField, IntegerField
from wtforms.validators import DataRequired, NumberRange

from EvalO.model import Ressource, Apprentissage, Competence, Etudiant, Groupe, critere

class FormLienGit(FlaskForm):
    def __init__(self, num_evaluation, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.num_evaluation = num_evaluation
    lien_git=StringField("Lien Github", validators=[DataRequired()])



class AutoEvalForm(FlaskForm):
    note = FloatField('Predire la note', validators=[DataRequired()])


class FeedbackForm(FlaskForm):
    feedback = TextAreaField('Votre feedback', validators=[DataRequired()],
                             render_kw={"class": "form-control", "rows": 6, "placeholder": "Écrivez votre feedback..."})
    

class CreerEvaluationForm(FlaskForm):

    def __init__(self, promo_cible, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_ressource.choices = Ressource.liste_ressource(promo_cible)

    nom_evaluation = StringField('Nom de l\'évaluation', validators=[DataRequired()])
    combo_box_ressource = SelectField('Ressource associée' ,validators=[DataRequired()])
    coef_evaluation = FloatField('Coefficient de l\'évaluation', validators=[DataRequired()])


class NoterEtudiantForm(FlaskForm):
    def __init__(self, promo_cible, etudiants_a_retirer , *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_etudiant.choices = Etudiant.liste_etudiant(promo_cible, etudiants_a_retirer)

    combo_box_etudiant = SelectField('Etudiant associée' ,validators=[DataRequired()], coerce=int)
    note = FloatField('Note', validators=[DataRequired()])
    

class CreerSaeForm(FlaskForm):

    def __init__(self, promo_cible, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.combo_box_ressource.choices = Ressource.liste_ressource_sae(promo_cible)

    nom_sae = StringField('Nom de la SAE', validators=[DataRequired()])
    combo_box_ressource = SelectField('Ressource associée' ,validators=[DataRequired()])
    coef_sae = FloatField('Coefficient de la SAE', validators=[DataRequired()])

    # checkbox_demander_git = BooleanField('Demander un dépôt Git')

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
        self.acs_associe.choices = Apprentissage.liste_acs()
        if engroupe:
            self.checkbox_en_groupe.choices = [('O','Individuel'), ('N','En groupe')]
        else:
            self.checkbox_en_groupe.choices = [('O','Individuel')]


    nom_critere = StringField('Nom du critère', validators=[DataRequired()])
    nbr_points_critere = FloatField('Nombre de points du critère', validators=[DataRequired()])
    acs_associe = SelectField('ACS associé' ,validators=[DataRequired()])
    checkbox_en_groupe = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])

class AjouterLivrableForm(FlaskForm):

    def __init__(self, engroupe=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if engroupe:
            self.checkbox_en_groupe.choices = [('O','Individuel'), ('N','En groupe')]
        else:
            self.checkbox_en_groupe.choices = [('O','Individuel')]
    

    nom_livrable = StringField('Nom du livrable', validators=[DataRequired()])
    nbr_points_livrable = FloatField('Nombre de points du livrable', validators=[DataRequired()])
    checkbox_en_groupe = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])

class AjouterBonusForm(FlaskForm):

    def __init__(self, engroupe=False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if engroupe:
            self.checkbox_en_groupe.choices = [('O','Individuel'), ('N','En groupe')]
        else:
            self.checkbox_en_groupe.choices = [('O','Individuel')]


    nom_bonus = StringField('Nom du bonus', validators=[DataRequired()])
    nbr_points_bonus = FloatField('Nombre de points du bonus', validators=[DataRequired()])
    checkbox_en_groupe = SelectField('Critère individuel ou en groupe', validators=[DataRequired()])


class RejoindreUnGroupeForm(FlaskForm):
    def __init__(self, num_evaluation, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.nom_groupe.choices = Groupe.liste_groupe(num_evaluation)
    nom_groupe = SelectField('Nom de groupe', validators=[DataRequired()], coerce=int)


class FormerGroupeForm(FlaskForm):  
    nom_groupe = StringField('Nom du groupe', validators=[DataRequired()])

class BaremeForm(FlaskForm):
    """Formulaire de lecture seule pour afficher le barème d'une évaluation"""
    
    def __init__(self, evaluation, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.evaluation = evaluation
        
        # Récupérer les données via les méthodes du modèle
        self.criteres = evaluation.get_relation_critere()
        self.livrables = evaluation.get_relation_livrables()
        self.bonus = evaluation.get_relation_bonus()
        self.competences = evaluation.competences_evaluation()
        
        # Organiser les critères par compétence et ACS
        self.criteres_par_competence = self._organiser_criteres_par_competence()
        
        # Calculer les totaux
        self.total_points_groupe = self._calculer_total_points(en_groupe=False)
        self.total_points_individuel = self._calculer_total_points(en_groupe=True)
        self.total_bonus_groupe = self._calculer_total_bonus(en_groupe=False)
        self.total_bonus_individuel = self._calculer_total_bonus(en_groupe=True)
        self.total_livrables_groupe = self._calculer_total_livrables(en_groupe=False)
        self.total_livrables_individuel = self._calculer_total_livrables(en_groupe=True)
        
        # Totaux globaux
        self.total_global_groupe = self.total_points_groupe + self.total_livrables_groupe
        self.total_global_individuel = self.total_points_individuel + self.total_livrables_individuel
        self.total_sur_20_groupe = self.total_global_groupe + self.total_bonus_groupe
        self.total_sur_20_individuel = self.total_global_individuel + self.total_bonus_individuel
    
    def _organiser_criteres_par_competence(self):
        """Organise les critères par compétence et ACS"""
        organisation = {}
        
        if not self.criteres:
            return organisation
        
        for critere in self.criteres:
            if critere.num_apprentissage:
                acs = critere.get_apprentissage_associe()
                if acs:
                    # Récupérer la compétence via l'ACS
                    competence = acs.get_relation_competence()
                    if competence:
                        comp_nom = competence.get_nom_competence()
                        acs_nom = acs.get_num_apprentissage()
                        acs_description = acs.get_description_apprentissage()
                        
                        if comp_nom not in organisation:
                            organisation[comp_nom] = {}
                        
                        if acs_nom not in organisation[comp_nom]:
                            organisation[comp_nom][acs_nom] = {
                                'description': acs_description,
                                'criteres': []
                            }
                        
                        organisation[comp_nom][acs_nom]['criteres'].append(critere)
        
        return organisation
    
    def _calculer_total_points(self, en_groupe):
        """Calcule le total des points pour les critères
        en_groupe=False pour groupe, en_groupe=True pour individuel"""
        total = 0
        if self.criteres:
            for c in self.criteres:
                if en_groupe == c.critere_est_individuel():
                    total += c.bareme_critere
        return total
    
    def _calculer_total_livrables(self, en_groupe):
        """Calcule le total des points pour les livrables
        en_groupe=False pour groupe, en_groupe=True pour individuel"""
        total = 0
        if self.livrables:
            for l in self.livrables:
                if en_groupe == l.est_individuel():
                    total += l.bareme_livrable
        return total
    
    def _calculer_total_bonus(self, en_groupe):
        """Calcule le total des bonus
        en_groupe=False pour groupe, en_groupe=True pour individuel"""
        total = 0
        if self.bonus:
            for b in self.bonus:
                if en_groupe == b.est_individuel():
                    total += b.bareme_bonus
        return total
    
    def get_ressource_nom(self):
        """Récupère le nom de la ressource"""
        ressource = self.evaluation.get_ressource()
        return ressource.get_nom_ressource() if ressource else 'N/A'
    
    def get_date_creation(self):
        """Récupère la date de création formatée"""
        return self.evaluation.get_date()
    
    def git_est_demande(self):
        """Vérifie si Git est demandé"""
        return self.evaluation.git_demande
    
    def get_livrables_groupes(self):
        """Retourne les livrables en groupe (livrable_individuel=False)"""
        if not self.livrables:
            return []
        return [l for l in self.livrables if not l.livrable_individuel]
    
    def get_livrables_individuels(self):
        """Retourne les livrables individuels (livrable_individuel=True)"""
        if not self.livrables:
            return []
        return [l for l in self.livrables if l.livrable_individuel]
    
    def get_bonus_groupes(self):
        """Retourne les bonus en groupe (bonus_individuel=False)"""
        if not self.bonus:
            return []
        return [b for b in self.bonus if not b.bonus_individuel]
    
    def get_bonus_individuels(self):
        """Retourne les bonus individuels (bonus_individuel=True)"""
        if not self.bonus:
            return []
        return [b for b in self.bonus if b.bonus_individuel]