from flask_wtf import FlaskForm
from EvalO.model import ObtenirTotal, Recevoir

class BaremeForm(FlaskForm):
    """
    Formulaire READ-ONLY :
    - structure le barème
    - calcule les totaux
    - expose les notes et infos pédagogiques
    """

    def __init__(self, evaluation):
        super().__init__()
        self.evaluation = evaluation
        self.github = evaluation.get_git_demande()

        self.criteres = evaluation.get_relation_critere()
        self.livrables = evaluation.get_relation_livrables()
        self.bonus = evaluation.get_relation_bonus()

        self.criteres_par_competence = self._organiser_criteres()

        self.total_groupe = self._total(('groupe', 'mixte'))
        self.total_individuel = self._total(('individuel', 'mixte'))

    def get_evaluation(self):
        return self.evaluation

    def _organiser_criteres(self):
        organisation = {}

        for critere in self.criteres:
            acs = critere.get_apprentissage_associe()
            if not acs:
                continue

            competence = acs.get_relation_competence()
            if not competence:
                continue

            nom_competence = competence.get_nom_competence()
            num_acs = acs.get_num_apprentissage()

            organisation.setdefault(nom_competence, {})
            organisation[nom_competence].setdefault(num_acs, {
                "description": acs.get_description_apprentissage(),
                "criteres": []
            })

            organisation[nom_competence][num_acs]["criteres"].append(critere)

        return organisation

    def _total(self, individuel: tuple):
        total = 0

        for critere in self.criteres:
            if critere.get_mode_evaluation() == individuel[0] or critere.get_mode_evaluation() == individuel[1]:
                total += critere.get_bareme_critere()

        for livrable in self.livrables:
            if livrable.get_mode_evaluation() == individuel[0] or livrable.get_mode_evaluation() == individuel[1]:
                total += livrable.get_bareme_livrable()
        return total

    def livrables_groupes(self):
        return [livrable for livrable in self.livrables if livrable.get_mode_evaluation() == 'groupe']

    def livrables_mixte(self):
        return [livrable for livrable in self.livrables if livrable.get_mode_evaluation() == 'mixte']

    def livrables_individuels(self):
        return [livrable for livrable in self.livrables if livrable.get_mode_evaluation() == 'individuel']

    def bonus_mixte(self):
        return [bonus_evaluation for bonus_evaluation in self.bonus if bonus_evaluation.get_mode_evaluation() == 'mixte']

    def bonus_groupes(self):
        return [bonus_evaluation for bonus_evaluation in self.bonus if bonus_evaluation.get_mode_evaluation() == 'groupe']

    def bonus_individuels(self):
        return [bonus_evaluation for bonus_evaluation in self.bonus if bonus_evaluation.get_mode_evaluation() == 'individuel']

    def note_finale_etudiant(self, id_etudiant):
        recevoir = Recevoir.get_one(id_etudiant, self.evaluation.get_num_evaluation())
        return recevoir.get_note_finale() if recevoir else None

    def note_auto_eval(self, id_etudiant):
        obtenir_total = ObtenirTotal.get_one(id_etudiant, self.evaluation.get_num_evaluation())
        return obtenir_total.get_note_auto_eval() if obtenir_total else None

    @classmethod
    def note_groupe(cls, groupe):
        return groupe.get_note_groupe() if groupe else None

    def get_nom_ressource(self):
        ressource_evaluation = self.evaluation.get_ressource()
        return ressource_evaluation.get_nom_ressource() if ressource_evaluation else "N/A"

    def get_enseignant(self):
        ressource_evaluation = self.evaluation.get_ressource()
        return ressource_evaluation.get_relation_enseignant() if ressource_evaluation else None

    def choix_note_groupe(self):
        ressource_evaluation = self.evaluation.get_ressource()
        return ressource_evaluation.ressource_est_en_groupe() if ressource_evaluation else False

    def consigne_evaluation(self):
        return self.evaluation.get_description()

    def git_est_demande(self):
        return self.evaluation.get_git_demande()
    
    def get_total_absolu(self):
        """
        Calcule la somme brute de tous les critères et livrables.
        C'est le dénominateur (ex: note sur 60).
        """
        total = 0
        for critere in self.criteres:
            total += critere.get_bareme_critere()
        for livrable in self.livrables:
            total += livrable.get_bareme_livrable()
        return total
    
    def get_total_groupe(self):
        return self.total_groupe

    def get_total_individuel(self):
        return self.total_individuel

    def get_criteres_par_competence(self):
        return self.criteres_par_competence

    def get_livrables(self):
        return self.livrables

    def get_bonus(self):
        return self.bonus

    def get_github(self):
        return self.github